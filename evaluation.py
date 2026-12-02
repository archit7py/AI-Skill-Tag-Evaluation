from pathlib import Path

from src.evaluator import (
    load_evaluation_data,
    evaluate_dataset
)

from src.metrics import (
    calculate_metrics,
    save_metrics
)

from src.error_analysis import (
    analyze_errors,
    print_error_summary
)


BASE_DIR = Path(__file__).resolve().parent

OUTPUT_DIR = BASE_DIR / "outputs"

EVALUATION_PATH = OUTPUT_DIR / "evaluation.xlsx"


def main():

    print("\n========================================")
    print(" AI JOB DESCRIPTION SKILL TAG EVALUATION")
    print("========================================")

    # STEP 1: Load datasets
    print("\n[1/4] Loading datasets...")

    jobs, ground_truth, approved_skills = load_evaluation_data()

    print(f"Loaded {len(jobs)} job descriptions.")
    print(f"Loaded {len(approved_skills)} approved skills.")

    # STEP 2: Evaluate model predictions
    print("\n[2/4] Evaluating model predictions...")

    evaluation = evaluate_dataset(
        jobs,
        ground_truth,
        approved_skills
    )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    evaluation.to_excel(
        EVALUATION_PATH,
        index=False,
        sheet_name="Detailed Evaluation"
    )

    print("Evaluation completed.")
    print(f"Results saved to: {EVALUATION_PATH}")

    # STEP 3: Calculate performance metrics
    print("\n[3/4] Calculating performance metrics...")

    metrics = calculate_metrics(evaluation)

    save_metrics(metrics)

    print("\n========== PERFORMANCE RESULTS ==========")

    print("Total Job Descriptions:", metrics["total_jobs"])

    print("Correct Tags:", metrics["total_correct"])

    print("Wrong Tags:", metrics["total_wrong"])

    print("Missing Required Skills:", metrics["total_missing"])

    print(f"Precision: {metrics['precision']:.2f}%")

    print(f"Required-Skill Recall: {metrics['recall']:.2f}%")

    # STEP 4: Perform error analysis
    print("\n[4/4] Performing error analysis...")

    errors = analyze_errors()

    print_error_summary(errors)

    print("\n========================================")
    print(" EVALUATION PIPELINE COMPLETED")
    print("========================================")

    print("\nGenerated files:")

    print("- outputs/evaluation.xlsx")
    print("- outputs/metrics_summary.csv")
    print("- outputs/error_analysis.csv")


if __name__ == "__main__":

    main()