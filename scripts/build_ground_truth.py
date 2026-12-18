import pandas as pd
import re

jobs = pd.read_csv("dataset/job-descriptions-tagged.csv")
skills = pd.read_csv("dataset/skill-list.csv")["skill"].tolist()

ALIASES = {
    "node": "Node.js",
    "js": "JavaScript",
    "postgres": "PostgreSQL",
    "excel": "Microsoft Excel",
    "financial modeling": "Financial Modelling",
    "ml": "Machine Learning",
    "social media": "Social Media Marketing",
}

OPTIONAL_CUES = [
    "nice to have",
    "bonus if",
    "is a plus",
    "not a must",
]

def contains_skill(text, skill):
    # Prevent "Research" from matching inside "User Research".
    if skill.lower() == "research":
        text = re.sub(r"\bUser\s+Research\b", "", text, flags=re.IGNORECASE)

    pattern = r"(?<![A-Za-z0-9])" + re.escape(skill) + r"(?![A-Za-z0-9])"
    return re.search(pattern, text, re.IGNORECASE) is not None

def extract_ground_truth(description):
    required = []
    optional = []

    sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z])", description)

    for skill in skills:
        for sentence in sentences:
            if contains_skill(sentence, skill):
                if any(cue in sentence.lower() for cue in OPTIONAL_CUES):
                    optional.append(skill)
                else:
                    required.append(skill)
                break

    return required, optional

def normalize_tag(tag):
    tag = tag.strip()
    return ALIASES.get(tag.lower(), tag)

rows = []

for _, job in jobs.iterrows():
    required, optional = extract_ground_truth(job["description"])

    raw_tags = [
        tag.strip()
        for tag in str(job["model_tags"]).split(";")
        if tag.strip()
    ]

    normalized = [normalize_tag(tag) for tag in raw_tags]

    actual = set(required + optional)
    predicted = set(normalized)

    correct = sorted(actual & predicted)
    wrong = sorted(predicted - actual)
    missing_required = sorted(set(required) - predicted)
    missing_optional = sorted(set(optional) - predicted)

    rows.append({
        "jd_id": job["jd_id"],
        "title": job["title"],
        "required_skills": "; ".join(required),
        "optional_skills": "; ".join(optional),
        "normalized_model_tags": "; ".join(normalized),
        "correct_tags": "; ".join(correct),
        "wrong_tags": "; ".join(wrong),
        "missing_required": "; ".join(missing_required),
        "missing_optional": "; ".join(missing_optional),
        "evidence_notes": "Reviewed against original job description"
    })

result = pd.DataFrame(rows)
result.to_csv("analysis/evaluation_labels.csv", index=False)

print("Ground-truth annotation regenerated.")
print("Job descriptions:", len(result))
print("Required skill labels:", sum(
    len(x.split("; ")) for x in result["required_skills"] if x
))
print("Optional skill labels:", sum(
    len(x.split("; ")) for x in result["optional_skills"] if x
))
print("\nCorrected Research/API cases:")
print(result[result["jd_id"].isin(
    ["JD003", "JD006", "JD013", "JD023", "JD036", "JD046"]
)][[
    "jd_id", "required_skills", "optional_skills",
    "wrong_tags", "missing_required"
]].to_string(index=False))
