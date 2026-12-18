#!/usr/bin/env python3
"""
split_units.py -- detect unit boundaries in a course-notes PDF and split it
into one folder per unit.

Two-step by design. Run --detect first, show the user the proposed boundaries,
get confirmation, THEN run --split. Blind splitting on a misread heading
silently corrupts every downstream step, and the learner won't notice until
half a unit is missing.

Usage:
    python split_units.py --detect notes.pdf
    python split_units.py --detect notes.pdf --pattern "Module"
    python split_units.py --split notes.pdf --out ./course --boundaries boundaries.json

Outputs (on --split):
    <out>/unit-01-<slug>/source.pdf     the unit's pages
    <out>/unit-01-<slug>/raw_text.md    extracted text, line-numbered
    <out>/units.json                    machine-readable manifest
"""

import argparse
import json
import os
import re
import sys

try:
    from pypdf import PdfReader, PdfWriter
except ImportError:
    sys.exit("pypdf missing. Install with: pip install pypdf --break-system-packages")

try:
    import pdfplumber
    HAVE_PLUMBER = True
except ImportError:
    HAVE_PLUMBER = False


# Ordered by confidence. Roman numerals first: "UNIT II" is a far stronger
# signal than a bare "2." which shows up in body text constantly.
HEADING_PATTERNS = [
    r"^\s*UNIT\s*[-–—:]?\s*([IVXLC]+)\b(.*)$",
    r"^\s*UNIT\s*[-–—:]?\s*(\d+)\b(.*)$",
    r"^\s*MODULE\s*[-–—:]?\s*([IVXLC]+|\d+)\b(.*)$",
    r"^\s*CHAPTER\s*[-–—:]?\s*([IVXLC]+|\d+)\b(.*)$",
    r"^\s*PART\s*[-–—:]?\s*([IVXLC]+|\d+)\b(.*)$",
    r"^\s*SECTION\s*[-–—:]?\s*([IVXLC]+|\d+)\b(.*)$",
]

ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def roman_to_int(s):
    s = s.upper()
    total, prev = 0, 0
    for ch in reversed(s):
        val = ROMAN.get(ch, 0)
        total = total - val if val < prev else total + val
        prev = max(prev, val)
    return total


def slugify(text, maxlen=40):
    text = re.sub(r"[^\w\s-]", "", text or "").strip().lower()
    text = re.sub(r"[\s_-]+", "-", text)
    return text[:maxlen].strip("-") or "unit"


def page_texts(path):
    """Return list of page text. pdfplumber is slower but much better on
    multi-column and table-heavy lecture notes, so prefer it."""
    if HAVE_PLUMBER:
        out = []
        with pdfplumber.open(path) as pdf:
            for pg in pdf.pages:
                out.append(pg.extract_text() or "")
        return out
    reader = PdfReader(path)
    return [(pg.extract_text() or "") for pg in reader.pages]


def from_outline(path):
    """PDF bookmarks, when present, beat any heuristic. Try them first."""
    try:
        reader = PdfReader(path)
        outline = reader.outline
    except Exception:
        return []
    hits = []

    def walk(items):
        for it in items:
            if isinstance(it, list):
                walk(it)
                continue
            try:
                title = str(it.title).strip()
                pno = reader.get_destination_page_number(it)
            except Exception:
                continue
            for pat in HEADING_PATTERNS:
                if re.match(pat, title, re.IGNORECASE):
                    hits.append({"page": pno, "title": title, "source": "outline"})
                    break

    try:
        walk(outline)
    except Exception:
        return []
    return hits


def from_text(pages, extra_pattern=None):
    pats = list(HEADING_PATTERNS)
    if extra_pattern:
        pats.insert(0, r"^\s*(" + re.escape(extra_pattern) + r")\s*[-–—:]?\s*([IVXLC]+|\d+)\b(.*)$")

    hits = []
    for pno, text in enumerate(pages):
        # Only the first few lines of a page: a real unit heading starts a page
        # or sits near the top. Mid-page matches are usually cross-references
        # like "as discussed in Unit II".
        for line in [ln.strip() for ln in text.splitlines() if ln.strip()][:6]:
            if len(line) > 90:
                continue
            for pat in pats:
                m = re.match(pat, line, re.IGNORECASE)
                if m:
                    hits.append({"page": pno, "title": line, "source": "text"})
                    break
            else:
                continue
            break
    return hits


def dedupe(hits):
    """Collapse hits on the same page and drop repeats of an identical title
    (running headers repeat the unit name on every page of that unit)."""
    seen_pages, seen_titles, out = set(), set(), []
    for h in sorted(hits, key=lambda x: x["page"]):
        key = re.sub(r"\s+", " ", h["title"]).lower()
        if h["page"] in seen_pages or key in seen_titles:
            continue
        seen_pages.add(h["page"])
        seen_titles.add(key)
        out.append(h)
    return out


def build_boundaries(hits, total_pages):
    units = []
    for i, h in enumerate(hits):
        start = h["page"]
        end = hits[i + 1]["page"] - 1 if i + 1 < len(hits) else total_pages - 1
        if end < start:
            continue
        num = i + 1
        for pat in HEADING_PATTERNS:
            m = re.match(pat, h["title"], re.IGNORECASE)
            if m:
                tok = m.group(1)
                num = roman_to_int(tok) if not tok.isdigit() else int(tok)
                break
        units.append({
            "unit_number": num,
            "title": re.sub(r"\s+", " ", h["title"]).strip(),
            "start_page": start,
            "end_page": end,
            "page_count": end - start + 1,
        })
    return units


def do_detect(args):
    pages = page_texts(args.detect)
    total = len(pages)

    hits = dedupe(from_outline(args.detect))
    source = "outline"
    if len(hits) < 2:
        hits = dedupe(from_text(pages, args.pattern))
        source = "text"

    units = build_boundaries(hits, total)
    result = {
        "pdf": os.path.abspath(args.detect),
        "total_pages": total,
        "detection_source": source,
        "units": units,
    }

    print(json.dumps(result, indent=2))
    print(f"\n--- {len(units)} unit(s) detected from {total} pages via {source} ---",
          file=sys.stderr)
    if not units:
        print("No headings matched. Re-run with --pattern 'YourWord', or hand-write "
              "boundaries.json using the schema above (0-indexed pages).", file=sys.stderr)
    else:
        covered = sum(u["page_count"] for u in units)
        if units[0]["start_page"] > 0:
            print(f"NOTE: pages 0-{units[0]['start_page']-1} sit before unit 1 "
                  f"(cover/TOC/syllabus). They are not in any unit.", file=sys.stderr)
        print(f"Pages inside units: {covered}/{total}", file=sys.stderr)
    return 0


def do_split(args):
    with open(args.boundaries) as f:
        spec = json.load(f)
    units = spec["units"]
    src = spec.get("pdf", args.split)

    reader = PdfReader(src)
    pages = page_texts(src)
    os.makedirs(args.out, exist_ok=True)
    manifest = []

    for u in units:
        folder = os.path.join(
            args.out, f"unit-{u['unit_number']:02d}-{slugify(u['title'])}")
        os.makedirs(folder, exist_ok=True)

        writer = PdfWriter()
        for p in range(u["start_page"], u["end_page"] + 1):
            writer.add_page(reader.pages[p])
        pdf_path = os.path.join(folder, "source.pdf")
        with open(pdf_path, "wb") as fh:
            writer.write(fh)

        # Line-numbered text is what makes the coverage ledger checkable later.
        # Without stable line IDs there is no way to prove nothing was skipped.
        lines, ln = [], 1
        for p in range(u["start_page"], u["end_page"] + 1):
            lines.append(f"\n<!-- pdf page {p + 1} -->\n")
            for raw in pages[p].splitlines():
                if raw.strip():
                    lines.append(f"{ln:04d}| {raw.rstrip()}")
                    ln += 1
        txt_path = os.path.join(folder, "raw_text.md")
        with open(txt_path, "w") as fh:
            fh.write(f"# {u['title']}\n\n"
                     f"Source pages {u['start_page']+1}-{u['end_page']+1}. "
                     f"{ln-1} content lines.\n")
            fh.write("\n".join(lines))

        manifest.append({**u, "folder": folder, "content_lines": ln - 1})
        print(f"{folder}  ({u['page_count']} pages, {ln-1} lines)", file=sys.stderr)

    with open(os.path.join(args.out, "units.json"), "w") as fh:
        json.dump({"source_pdf": src, "units": manifest}, fh, indent=2)
    print(json.dumps({"units": manifest}, indent=2))
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--detect", metavar="PDF", help="detect unit boundaries, print JSON")
    ap.add_argument("--split", metavar="PDF", help="split PDF using --boundaries")
    ap.add_argument("--boundaries", help="JSON file from --detect (possibly hand-edited)")
    ap.add_argument("--out", default="./course", help="output root (default ./course)")
    ap.add_argument("--pattern", help="extra heading word, e.g. 'Lecture'")
    args = ap.parse_args()

    if args.detect:
        return do_detect(args)
    if args.split:
        if not args.boundaries:
            sys.exit("--split requires --boundaries")
        return do_split(args)
    ap.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
