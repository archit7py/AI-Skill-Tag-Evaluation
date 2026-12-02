import pandas as pd
from pathlib import Path

if __package__:
    from .skill_normalizer import (
        load_approved_skills,
        normalize_skill
    )
else:
    from skill_normalizer import (
        load_approved_skills,
        normalize_skill
    )


BASE_DIR = Path(__file__).resolve().parent.parent

JOBS_PATH = BASE_DIR / "data" / "job-descriptions-tagged.csv"
GROUND_TRUTH_PATH = BASE_DIR / "data" / "ground_truth.csv"


def load_evaluation_data():

    jobs = pd.read_csv(JOBS_PATH)

    ground_truth = pd.read_csv(GROUND_TRUTH_PATH)

    approved_skills = load_approved_skills()

    return jobs, ground_truth, approved_skills


# Convert semicolon-separated skills into a list
def parse_skills(value):

    if pd.isna(value):
        return []

    return [
        skill.strip()
        for skill in str(value).split(";")
        if skill.strip()
    ]


# Evaluate one job description
def evaluate_job(row, approved_skills):

    required = set(parse_skills(row["required_skills"]))

    optional = set(parse_skills(row["optional_skills"]))

    predictions = parse_skills(row["model_tags"])

    relevant_skills = required | optional

    normalized_predictions = set()

    unmatched_predictions = []

    # Normalize model predictions
    for skill in predictions:

        normalized = normalize_skill(
            skill,
            approved_skills
        )

        if normalized:

            normalized_predictions.add(normalized)

        else:

            unmatched_predictions.append(skill)

    # Correct predictions include required and optional skills
    correct = normalized_predictions & relevant_skills

    # Predicted skills that are not supported by the description
    wrong = (
        normalized_predictions - relevant_skills
    ) | set(unmatched_predictions)

    # Only missing required skills count as false negatives
    missing = required - normalized_predictions

    # Separate required and optional matches
    required_correct = normalized_predictions & required

    optional_correct = normalized_predictions & optional

    return {
        "correct_tags": "; ".join(sorted(correct)),
        "wrong_tags": "; ".join(sorted(wrong)),
        "missing_tags": "; ".join(sorted(missing)),

        "required_matched": "; ".join(sorted(required_correct)),

        "optional_matched": "; ".join(sorted(optional_correct)),

        "correct_count": len(correct),

        "wrong_count": len(wrong),

        "missing_count": len(missing),

        "required_correct_count": len(required_correct),

        "optional_correct_count": len(optional_correct),

        "required_skill_count": len(required),

        "optional_skill_count": len(optional),

        "prediction_count": len(normalized_predictions) + len(unmatched_predictions)
    }


# Evaluate all job descriptions
def evaluate_dataset(jobs, ground_truth, approved_skills):

    merged = jobs.merge(
        ground_truth,
        on="jd_id",
        how="left",
        validate="one_to_one"
    )

    if merged["required_skills"].isnull().any():

        raise ValueError("Some job descriptions have no ground truth annotations.")

    results = []

    for _, row in merged.iterrows():

        result = evaluate_job(row, approved_skills)

        result["jd_id"] = row["jd_id"]

        result["title"] = row["title"]

        results.append(result)

    return pd.DataFrame(results)


if __name__ == "__main__":

    jobs, ground_truth, approved_skills = load_evaluation_data()

    evaluation = evaluate_dataset(
        jobs,
        ground_truth,
        approved_skills
    )

    # Save detailed evaluation
    output_path = BASE_DIR / "outputs" / "evaluation.xlsx"

    evaluation.to_excel(
        output_path,
        index=False,
        sheet_name="Detailed Evaluation"
    )

    print("\n========== EVALUATION COMPLETED ==========")

    print("Total Job Descriptions:", len(evaluation))

    print("Correct Tags:", evaluation["correct_count"].sum())

    print("Wrong Tags:", evaluation["wrong_count"].sum())

    print("Missing Required Skills:", evaluation["missing_count"].sum())

    print("\nEvaluation saved at:", output_path)