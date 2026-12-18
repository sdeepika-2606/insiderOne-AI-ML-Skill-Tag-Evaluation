# AI & ML Skill Tag Evaluation

**Evaluating the accuracy of AI-generated skill tags across 50 synthetic job descriptions.**

## 📌 Project Overview

This project evaluates how accurately an AI-based skill-tagging system identifies skills from job descriptions.

The evaluation uses 50 synthetic job descriptions and an official vocabulary of 54 skills. The predicted tags are compared against manually reviewed, rule-assisted ground-truth labels to identify:

- Correctly predicted skills
- Incorrect or unsupported predictions
- Missing required skills
- Missing optional skills

The objective is to understand how reliable AI-generated skill tags are and identify improvements that can make skill extraction more accurate.

## 🎯 Objectives

- Evaluate AI-generated skill tags across all 50 job descriptions.
- Identify false-positive and false-negative predictions.
- Distinguish required skills from optional skills.
- Measure precision, recall, and F1-score.
- Analyze recurring error patterns.
- Recommend an improvement strategy for the tagging process.

## 📊 Dataset

| Dataset component | Details |
|---|---:|
| Job descriptions | 50 |
| Official skill vocabulary | 54 |
| Required skill labels | 179 |
| Optional skill labels | 48 |
| Total expected skill labels | 227 |
| Model-predicted tags | 200 |

All job descriptions are synthetic and used for evaluation purposes.

## 📈 Evaluation Results

| Metric | Result |
|---|---:|
| Correct predictions | 171 |
| Incorrect predictions | 29 |
| Missing required skills | 26 |
| Missing optional skills | 30 |
| Precision | **85.50%** |
| Overall Recall | **75.33%** |
| Required-Skill Recall | **85.47%** |
| F1-Score | **80.09%** |

### Metric Calculation

- **Precision:** 171 / 200 = 85.50%
- **Overall Recall:** 171 / 227 = 75.33%
- **Required-Skill Recall:** 153 / 179 = 85.47%
- **F1-Score:** 80.09%

## 🔍 Key Failure Patterns

### 1. Unsupported Soft-Skill Predictions

The system sometimes predicts generic soft skills without sufficient evidence in the job description.

Examples:
- Leadership – JD003
- Teamwork – JD001
- Time Management – JD008

### 2. Unrelated Technical Skill Predictions

Some technical skills are incorrectly added even though the job descriptions do not support them.

Examples:
- SAP – JD004
- Blockchain – JD018
- Kubernetes – JD007

### 3. Missing Required Skills

The system occasionally fails to identify explicitly required skills.

Examples:
- React – JD002
- HR Operations and Interviewing – JD010
- Power BI – JD041

## 💡 Recommended Improvement

**Evidence-Grounded Skill Tagging**

The first recommended improvement is to require every predicted skill to have explicit supporting evidence in the job description.

The tagging process should:
1. Restrict predictions to the official skill vocabulary.
2. Validate every prediction against the original job description.
3. Separate required skills from optional skills.
4. Reject unsupported skill additions.
5. Evaluate improvements using the same dataset and metrics.

The improvement should reduce false positives while maintaining or increasing required-skill recall.

## 🛠️ Technologies Used

- Python
- Pandas
- Regular Expressions (Regex)
- CSV Data Processing
- Git and GitHub

## 📁 Repository Structure

```text
insiderOne-AI-ML-Skill-Tag-Evaluation/
│
├── dataset/
│   ├── job-descriptions-tagged.csv
│   └── skill-list.csv
│
├── analysis/
│   ├── evaluation_labels.csv
│   └── evaluation_methodology.md
│
├── scripts/
│   ├── build_ground_truth.py
│   ├── create_annotation_template.py
│   └── inspect_dataset.py
│
├── report/
│   └── evaluation_summary.md
│
└── .gitignore
```

## ▶️ How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/sdeepika-2606/insiderOne-AI-ML-Skill-Tag-Evaluation.git
```

### 2. Navigate to the Project

```bash
cd insiderOne-AI-ML-Skill-Tag-Evaluation
```

### 3. Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install pandas
```

### 5. Generate Evaluation Labels

```bash
python scripts/build_ground_truth.py
```

The generated evaluation labels are saved in:

```text
analysis/evaluation_labels.csv
```

## 📋 Deliverables

- Evaluation labels for all 50 job descriptions.
- Ground-truth extraction and evaluation script.
- Evaluation methodology documentation.
- Quantitative performance metrics.
- Failure-pattern analysis.
- Recommended improvement strategy.
- Evaluation summary report.

## ⚠️ Evaluation Disclaimer

This project uses a rule-based, Python-assisted evaluation approach with manually reviewed ground-truth extraction rules. It does not represent a newly trained machine-learning model or an independently validated human-annotated benchmark.

The results are specific to the supplied synthetic dataset and evaluation methodology.

## 👩‍💻 Author

**Deepika S.**

Department: CSE (Cybersecurity)

---

*An evaluation project exploring the reliability, accuracy, and limitations of AI-generated skill tagging.*
