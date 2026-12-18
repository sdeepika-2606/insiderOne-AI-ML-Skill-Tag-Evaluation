# AI and ML: How Often Are These Skill Tags Right?
## Evaluation Summary

### Dataset and Method
Evaluated all 50 synthetic job descriptions against the supplied official skill list. Each description was annotated for required and optional skills. Predicted tags were normalized for clear aliases (for example, Node → Node.js, Excel → Microsoft Excel, and ML → Machine Learning). Generic API was not treated as equivalent to REST APIs. A predicted tag was correct only when supported by the description and present in the official skill vocabulary. Unsupported tags were counted as wrong. Missing required and optional skills were tracked separately.

### Results

| Measure | Result |
|---|---:|
| Job descriptions evaluated | 50 |
| Required skill labels | 179 |
| Optional skill labels | 48 |
| Predicted tags | 200 |
| Correct tags | 171 |
| Wrong tags | 29 |
| Missing required skills | 26 |
| Missing optional skills | 30 |
| Precision | 85.50% |
| Required-skill recall | 85.47% |
| Overall recall | 75.33% |
| Overall F1 score | 80.09% |

Precision = 171 / 200. Overall recall = 171 / 227. Required-skill recall = 153 / 179. Overall F1 is calculated from precision and overall recall.

### Three Main Failure Patterns

**1. Unsupported soft-skill additions (16 wrong tags).** The model adds generic skills that are not supported by the job description: Leadership (7), Problem Solving (3), Teamwork (3), Communication (2), and Time Management (1). Examples: JD003 (Leadership), JD001 (Teamwork), and JD008 (Time Management).

**2. Unrelated or unsupported technical tags (12 wrong tags).** The model introduces technical skills absent from the description, including SAP (4), Blockchain (3), Kubernetes (3), and Machine Learning (2). Examples: JD004 (SAP), JD018 (Blockchain), and JD007 (Kubernetes). The remaining wrong tag is the generic API prediction in JD023, which does not establish REST API experience.

**3. Required-skill omissions (26 missed labels).** The model fails to capture some explicitly required skills. Examples: JD002 misses React; JD010 misses HR Operations and Interviewing; JD041 misses Power BI. These omissions can make a job appear less demanding than it actually is.

### Recommended First Fix

Use constrained, evidence-grounded tag generation. Require every predicted tag to map to an official skill and an explicit supporting phrase in the job description. Reject unsupported additions and distinguish required from optional skills. Evaluate the change on the same 50 descriptions by checking whether wrong tags decrease while required-skill recall improves, without reducing precision.

### Tool and Evaluation Disclosure
A Python script generated the labels, normalized aliases, matched predictions, and calculated metrics. The matching rules were inspected and corrected for the Research/User Research overlap and generic API ambiguity. These results are a rule-based evaluation of synthetic data; they should not be interpreted as an independently human-annotated benchmark.
