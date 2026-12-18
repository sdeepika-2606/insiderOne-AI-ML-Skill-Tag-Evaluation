# insiderOne AI/ML Internship
# Skill Tagging Evaluation Methodology

## 1. Objective
Evaluate the accuracy of AI-generated skill tags across 50
synthetic job descriptions using the official 54-skill vocabulary.

## 2. Ground Truth
Each job description will be manually reviewed.

Skills will be classified as:
- Required: Explicitly demanded by the employer.
- Optional: Described as bonus, preferred, nice-to-have or a plus.
- Not applicable: General statements that do not represent
  a skill in the official vocabulary.

## 3. Tag Classification
- Correct: Predicted skill matches a required or optional skill.
- Wrong: Predicted skill is unsupported by the description.
- Missing required: Required skill not predicted.
- Missing optional: Optional skill not predicted.

Optional omissions will be tracked separately and excluded
from required-skill recall.

## 4. Synonym Normalization
The following aliases will be normalized:

- Node -> Node.js
- JS -> JavaScript
- API -> REST APIs (only when context supports it)
- Postgres -> PostgreSQL
- Excel -> Microsoft Excel
- Financial Modeling -> Financial Modelling
- ML -> Machine Learning
- Social Media -> Social Media Marketing (when context supports it)

All normalized skills must belong to the official vocabulary.

## 5. Evaluation Metrics

Precision = Correct Predictions / Total Predictions

Required Recall = Correct Required Predictions /
                  Total Required Skills

F1-score = 2 * Precision * Recall / (Precision + Recall)

Optional skill coverage will be reported separately.

## 6. Evidence and Reproducibility
Every label will retain its jd_id and supporting job
description evidence.

All 50 descriptions will be evaluated.
Original datasets will remain unchanged.

## 7. Error Analysis
Errors will be grouped into three recurring patterns.
Each pattern will include 2-3 examples identified by jd_id.

## 8. Improvement Proposal
Recommend one targeted improvement and define how its
effectiveness will be evaluated using the same dataset.
