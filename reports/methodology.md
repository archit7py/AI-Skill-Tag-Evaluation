# Evaluation Methodology

## 1. Evaluation Objective

The objective is to measure the correctness of AI-generated
skill tags across 50 job descriptions using the approved
skill taxonomy.

## 2. Evaluation Rules

### Correct Predictions (True Positives)

A predicted skill is correct when it is supported by the
job description and belongs to the approved skill list.

Both required and optional skill predictions are accepted.

### Incorrect Predictions (False Positives)

A prediction is incorrect when:

- The skill is not supported by the job description.
- The skill is outside the approved skill taxonomy.

### Missing Skills (False Negatives)

A skill is considered missing when it is required by the
job description but was not identified by the model.

Missing optional skills are not penalized.

## 3. Synonym Handling

A predefined normalization map handles common variations:

- JS -> JavaScript
- ML -> Machine Learning
- Node -> Node.js
- Postgres -> PostgreSQL
- Excel -> Microsoft Excel
- Financial Modeling -> Financial Modelling

Matching is case-insensitive.

## 4. Evaluation Metrics

Precision measures the proportion of valid predictions
among all model predictions.

Recall measures the proportion of required skills
successfully identified by the model.

Precision = TP / (TP + FP)

Recall = TP / (TP + FN)

Optional skill predictions contribute to precision,
but optional skill omissions do not contribute to FN.

## 5. Evaluation Scope

All 50 job descriptions were evaluated.

The evaluation uses manually established ground-truth
annotations and set-based skill comparisons.