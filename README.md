# AI Job Description Skill Tag Evaluation

## Project Overview

This project evaluates an AI model that extracts skill tags from job descriptions. The objective is to measure how accurately the model identifies skills using an approved skill taxonomy and to identify patterns in incorrect and missed predictions.

The baseline evaluation covers **50 synthetic job descriptions** and **54 approved skills**.

## Problem Statement

Incorrect or incomplete skill tags can lead to poor job-to-student matching. This project compares the model-generated tags with reference annotations created from the job descriptions.

The evaluation identifies:

- Correctly predicted skills
- Incorrect or unsupported predictions
- Required skills missed by the model

## Dataset

The project uses the two supplied CSV files:

1. `job-descriptions-tagged.csv`
   - 50 synthetic job descriptions
   - Includes the model-generated skill tags (`model_tags`)
2. `skill-list.csv`
   - 54 approved skills in the skill taxonomy

`ground_truth.csv` contains the reference annotations for each job description, separated into required and optional skills, with supporting evidence from the description.

## Project Structure

```text
AI_Skill_Tag_Evaluation/
├── data/
│   ├── job-descriptions-tagged.csv
│   ├── skill-list.csv
│   └── ground_truth.csv
├── outputs/
│   ├── evaluation.xlsx
│   ├── metrics_summary.csv
│   └── error_analysis.csv
├── reports/
│   ├── methodology.md
│   └── final_report.pdf
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── skill_normalizer.py
│   ├── evaluator.py
│   ├── metrics.py
│   └── error_analysis.py
├── evaluation.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Evaluation Methodology

Each job description is compared against its reference annotations in `ground_truth.csv`.

### Correct predictions

A model prediction is counted as correct when it is supported by the job description and maps to a skill in the approved taxonomy. Supported optional-skill predictions are also treated as valid predictions.

### Incorrect predictions (False Positives)

A prediction is counted as incorrect when it is not supported by the job description or it does not map to an approved skill in the taxonomy.

### Missing required skills (False Negatives)

A skill is counted as missing when it is marked as required in the reference annotations but was not predicted by the model. Missing optional skills are not penalized.

### Skill normalization

A controlled synonym map handles selected spelling variations and abbreviations before comparison. The current mappings include:

| Model tag / variation | Approved taxonomy skill |
|---|---|
| JS | JavaScript |
| ML | Machine Learning |
| Node | Node.js |
| Postgres | PostgreSQL |
| Excel | Microsoft Excel |
| Financial Modeling | Financial Modelling |

The mapping is intentionally limited; related technologies are not automatically treated as synonyms.

## Evaluation Metrics

**Precision** measures the proportion of all model predictions that are supported. Correct required and optional predictions contribute to the numerator:

\[
\text{Precision} = \frac{\text{Correct required predictions} + \text{Correct optional predictions}}{\text{All model predictions}}
\]

**Required-skill recall** measures the proportion of required skills identified by the model. Optional skills are excluded from this calculation:

\[
\text{Required-skill Recall} = \frac{\text{Correct required predictions}}{\text{All required skills in the reference annotations}}
\]

## Baseline Results

The current evaluation run produced the following results:

| Metric | Result |
|---|---:|
| Job descriptions evaluated | 50 |
| Approved skills | 54 |
| Correct required predictions | 150 |
| Correct optional predictions | 20 |
| Total correct predictions | 170 |
| Incorrect predictions | 30 |
| Missing required skills | 27 |
| Precision | **85.00%** |
| Required-skill recall | **84.75%** |

These results are based on the current reference annotations and synonym map. Their reliability depends on the accuracy of those annotations and mappings.

## Error Analysis

The evaluation groups errors into three patterns:

| Failure pattern | Incorrect skill occurrences | Affected job descriptions | Examples from the current run |
|---|---:|---:|---|
| Unsupported approved-skill predictions | 12 | 12 | JD004 (SAP), JD005 (Machine Learning), JD007 (Kubernetes) |
| Out-of-taxonomy predictions | 18 | 17 | JD001 (Teamwork), JD003 (Leadership), JD008 (Time Management) |
| Missing required skills | 27 | 21 | JD002 (React), JD003 (Git), JD008 (Machine Learning) |

The detailed row-level results are saved in `outputs/error_analysis.csv`.

## Recommended Improvement

The first improvement proposed is **taxonomy-aware, evidence-backed skill extraction**:

1. Extract candidate skills from the job description.
2. Normalize selected aliases and spelling variations.
3. Validate candidate tags against the approved taxonomy.
4. Check that each candidate is supported by the description.
5. Preserve the distinction between required and optional skills.

This is a proposal; the improved system has not been implemented or experimentally evaluated. To test it, run the improved system on the same 50 descriptions and compare precision, required-skill recall, incorrect predictions, and missed required skills against this baseline.

## Technologies Used

- Python 3.11+
- Pandas
- NumPy
- OpenPyXL
- Matplotlib

## Installation and Execution

### Prerequisites

- Python 3.11 or above
- `pip`

### 1. Extract the project

Extract `AI_Skill_Tag_Evaluation.zip`.

### 2. Navigate to the project directory

```powershell
cd AI_Skill_Tag_Evaluation
```

### 3. Create a virtual environment

```powershell
python -m venv .venv
```

### 4. Activate the environment (Windows PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS/Linux, use:

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 6. Run the complete evaluation pipeline

From the project root, run:

```powershell
python evaluation.py
```

The main script loads the supplied datasets, evaluates the model predictions, calculates the metrics, performs error analysis, and regenerates the output files.

### Optional: Run individual modules

```powershell
python -m src.data_loader
python -m src.evaluator
python -m src.metrics
python -m src.error_analysis
```

## Generated Outputs

The evaluation pipeline generates:

- `outputs/evaluation.xlsx` — row-level correct, wrong, and missing skill labels for each job description
- `outputs/metrics_summary.csv` — aggregate counts, precision, and required-skill recall
- `outputs/error_analysis.csv` — error categories, skill occurrences, affected job IDs, and explanations

The one-page report is available at `reports/final_report.pdf`. The evaluation rules are documented in `reports/methodology.md`.

## Scope and Limitations

- The evaluation uses manually prepared reference annotations and a predefined synonym map; annotation and mapping decisions affect the reported metrics.
- The dataset is synthetic and contains 50 job descriptions, so the results should not be assumed to represent performance on real job postings.
- No model retraining or post-improvement experiment was performed. The reported metrics are baseline results for the supplied model tags.
- The project evaluates tag-level matching; it does not evaluate the downstream quality of student-to-job recommendations.

## AI Assistance Disclosure

ChatGPT was used to assist with:

- Initial Python code drafting and debugging.
- Initial ground-truth annotation preparation.
- Methodology drafting.
- README documentation.
  
## Work Performed by Me

- Set up the project structure and development environment.
- Planned the whole project and executed the implementation.
- Integrated and executed the Python evaluation pipeline.
- Identified and resolved implementation errors.
- Tested the individual modules and complete evaluation workflow.
- Reviewed the generated evaluation results and performance metrics.
- Used the evaluation outputs to prepare the final submission.

The ground-truth annotations were initially AI-generated and require independent semantic verification against the original job descriptions.

The proposed model improvement is a recommendation and was not experimentally implemented.

