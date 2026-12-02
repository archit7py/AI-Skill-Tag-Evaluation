import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

EVALUATION_PATH = BASE_DIR / "outputs" / "evaluation.xlsx"

SUMMARY_PATH = BASE_DIR / "outputs" / "metrics_summary.csv"


def calculate_metrics(evaluation):

    # Total correctly predicted required skills
    required_tp = int(
        evaluation["required_correct_count"].sum()
    )

    # Total correctly predicted optional skills
    optional_tp = int(
        evaluation["optional_correct_count"].sum()
    )

    # Total correct predictions
    total_correct = required_tp + optional_tp

    # Total wrong predictions
    total_wrong = int(
        evaluation["wrong_count"].sum()
    )

    # Total missed required skills
    total_missing = int(
        evaluation["missing_count"].sum()
    )

    # Precision denominator
    total_predictions = total_correct + total_wrong

    # Recall denominator
    total_required = required_tp + total_missing

    # Calculate Precision
    precision = (
        required_tp + optional_tp
    ) / total_predictions if total_predictions else 0

    # Calculate required-skill Recall
    recall = (
        required_tp
    ) / total_required if total_required else 0

    return {
        "total_jobs": len(evaluation),

        "required_correct": required_tp,

        "optional_correct": optional_tp,

        "total_correct": total_correct,

        "total_wrong": total_wrong,

        "total_missing": total_missing,

        "precision": precision * 100,

        "recall": recall * 100
    }


def save_metrics(metrics):

    summary = pd.DataFrame([

        {
            "Metric": "Total Job Descriptions",
            "Value": metrics["total_jobs"],
            "Unit": "Count"
        },

        {
            "Metric": "Correct Required Skills",
            "Value": metrics["required_correct"],
            "Unit": "Count"
        },

        {
            "Metric": "Correct Optional Skills",
            "Value": metrics["optional_correct"],
            "Unit": "Count"
        },

        {
            "Metric": "Total Correct Tags",
            "Value": metrics["total_correct"],
            "Unit": "Count"
        },

        {
            "Metric": "Total Wrong Tags",
            "Value": metrics["total_wrong"],
            "Unit": "Count"
        },

        {
            "Metric": "Missing Required Skills",
            "Value": metrics["total_missing"],
            "Unit": "Count"
        },

        {
            "Metric": "Precision",
            "Value": round(metrics["precision"], 2),
            "Unit": "Percentage"
        },

        {
            "Metric": "Required-Skill Recall",
            "Value": round(metrics["recall"], 2),
            "Unit": "Percentage"
        }

    ])

    summary.to_csv(SUMMARY_PATH, index=False)


def main():

    print("\nLoading evaluation results...")

    evaluation = pd.read_excel(EVALUATION_PATH)

    metrics = calculate_metrics(evaluation)

    save_metrics(metrics)

    print("\n========== MODEL PERFORMANCE ==========")

    print("Total Job Descriptions:", metrics["total_jobs"])

    print("Correct Required Skills:", metrics["required_correct"])

    print("Correct Optional Skills:", metrics["optional_correct"])

    print("Total Correct Tags:", metrics["total_correct"])

    print("Total Wrong Tags:", metrics["total_wrong"])

    print("Missing Required Skills:", metrics["total_missing"])

    print("\n========== PERFORMANCE METRICS ==========")

    print(f"Precision: {metrics['precision']:.2f}%")

    print(f"Required-Skill Recall: {metrics['recall']:.2f}%")

    print("\nMetrics saved successfully!")

    print("Output:", SUMMARY_PATH)


if __name__ == "__main__":

    main()