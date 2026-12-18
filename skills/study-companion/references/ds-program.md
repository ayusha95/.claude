# Data Science degree — course catalog

The learner's programme. Use it to (a) set up one course folder per course,
(b) know each course's assessment type, and (c) link concepts across courses.

**This is a starter scaffold, not the syllabus.** Topic lists below are the
standard content of such courses. Once the learner's own notes or assignment
brief for a course are ingested, the notes' topics and numbering replace the
list here. The exam follows the notes, not this file.

**Assessment type is unconfirmed until the learner says so.** Each course is
`notes` (taught from notes, examined), `assignment` (graded by a written
assignment on a topic), or `mixed`. Ask on first contact with a course and
record the answer in `PROGRAM.md`. Never guess it.

## Courses

| # | Folder | Course | Starter topics | Builds on |
|---|--------|--------|----------------|-----------|
| 01 | `01-data-science-and-society` | Data Science and Society | data ethics, bias and fairness, privacy and GDPR, explainability, societal impact, responsible AI | — |
| 02 | `02-programming-with-python` | Programming with Python | syntax, data types, control flow, functions, OOP, modules, files, errors, NumPy, pandas, plotting | — |
| 03 | `03-data-science` | Data Science | DS lifecycle / CRISP-DM, data collection, cleaning, EDA, visualisation, feature engineering, basic modelling | 02 |
| 04 | `04-advanced-statistics` | Advanced Statistics | probability, distributions, estimation (MLE), confidence intervals, hypothesis tests, regression, ANOVA, Bayesian inference, resampling | 02 |
| 05 | `05-cyber-security-and-protection` | Cyber Security and Protection | CIA triad, threats and attacks, cryptography basics, authentication, network security, data protection law, security of ML systems | 01 |
| 06 | `06-ai-and-mastering-prompt` | AI and Mastering Prompt | LLM basics, tokens and context, prompt patterns (zero/few-shot, chain-of-thought, role), evaluation of outputs, RAG, limits and risks | 02 |
| 07 | `07-machine-learning` | Machine Learning | supervised vs unsupervised, linear/logistic regression, trees and ensembles, SVM, k-NN, clustering, PCA, bias-variance, cross-validation, metrics | 02, 03, 04 |
| 08 | `08-deep-learning` | Deep Learning | perceptron, MLP, backpropagation, optimisers, regularisation, CNN, RNN/LSTM, transformers, transfer learning | 07 |
| 09 | `09-big-data-technology` | Big Data Technology | 5 Vs, distributed storage (HDFS), MapReduce, Spark, NoSQL, streaming (Kafka), data lakes and warehouses, cloud | 02, 03 |
| 10 | `10-current-topics-in-data-science` | Current Topics in Data Science | generative AI, LLMs, MLOps, federated learning, explainable AI, regulation (EU AI Act) | 07, 08 |
| 11 | `11-business-analyst-and-intelligence` | Business Analyst and Intelligence | BI lifecycle, KPIs, data warehousing, OLAP, ETL, dashboards, requirements analysis, decision support | 03 |
| 12 | `12-project-data-science-use-case` | Project: Data Science Use Case | problem framing, data sourcing, end-to-end pipeline, evaluation, reporting | 03, 07 |
| 13 | `13-software-for-data-intensive-science` | Software for Data Intensive Science | reproducibility, version control (git), environments, workflow tools, testing, HPC / parallel computing, data formats | 02 |
| 14 | `14-case-study-model-engineering` | Case Study: Model Engineering | model selection, hyperparameter tuning, pipelines, deployment, monitoring, MLOps | 07, 13 |
| 15 | `15-use-case-and-evaluation` | Use Case and Evaluation | use-case definition, evaluation metrics, A/B testing, business value, model validation, reporting results | 04, 07 |

## Cross-course links worth naming while teaching

When a topic in one course is load-bearing for another, say so in one line —
it turns 15 separate subjects into one connected map and halves revision.

- Variance, bias, MLE (04) → bias-variance trade-off, loss functions (07)
- Gradient / chain rule (04 maths refresher) → backpropagation (08)
- pandas / NumPy (02) → every practical example in 03, 07, 09, 14
- CRISP-DM (03) → structure of the project and case-study courses (12, 14, 15)
- Hypothesis tests (04) → A/B testing (15), model comparison (14)
- Fairness and bias (01) → model evaluation (15), current topics (10)
- Data protection law (01) → security and protection (05)
- MapReduce / Spark (09) → scaling ML (14)
