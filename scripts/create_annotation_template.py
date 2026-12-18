import pandas as pd

jobs = pd.read_csv("dataset/job-descriptions-tagged.csv")

columns = [
    "jd_id",
    "title",
    "required_skills",
    "optional_skills",
    "normalized_model_tags",
    "correct_tags",
    "wrong_tags",
    "missing_required",
    "missing_optional",
    "evidence_notes"
]

template = jobs[["jd_id", "title"]].copy()

for column in columns[2:]:
    template[column] = ""

template.to_csv(
    "analysis/evaluation_labels.csv",
    index=False
)

print("Annotation template created successfully.")
print("Total job descriptions:", len(template))
print("Columns:", len(template.columns))
print(template.head().to_string(index=False))
