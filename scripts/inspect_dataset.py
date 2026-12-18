import pandas as pd

jobs = pd.read_csv("dataset/job-descriptions-tagged.csv")
skills = pd.read_csv("dataset/skill-list.csv")

print("TOTAL JOB DESCRIPTIONS:", len(jobs))
print("TOTAL OFFICIAL SKILLS:", len(skills))
print("\nJOB DESCRIPTIONS:\n")

for _, row in jobs.iterrows():
    print("=" * 80)
    print(f"ID: {row['jd_id']}")
    print(f"TITLE: {row['title']}")
    print(f"DESCRIPTION: {row['description']}")
    print(f"MODEL TAGS: {row['model_tags']}")
    print()
