import pandas as pd
from pathlib import Path

from .skill_normalizer import load_approved_skills


BASE_DIR = Path(__file__).resolve().parent.parent

JOBS_PATH = BASE_DIR / "data" / "job-descriptions-tagged.csv"

EVALUATION_PATH = BASE_DIR / "outputs" / "evaluation.xlsx"

OUTPUT_PATH = BASE_DIR / "outputs" / "error_analysis.csv"


def parse_skills(value):

    if pd.isna(value):
        return []

    return [
        skill.strip()
        for skill in str(value).split(";")
        if skill.strip()
    ]


def analyze_errors():

    # Load datasets
    jobs = pd.read_csv(JOBS_PATH)

    evaluation = pd.read_excel(EVALUATION_PATH)

    approved_skills = load_approved_skills()

    approved_lower = {
        skill.lower() for skill in approved_skills
    }

    # Combine job information and evaluation results
    merged = jobs.merge(
        evaluation,
        on="jd_id",
        how="inner",
        validate="one_to_one",
        suffixes=("_job", "_evaluation")
    )

    errors = []

    for _, row in merged.iterrows():

        jd_id = row["jd_id"]

        title = row["title_job"]

        wrong_tags = parse_skills(row["wrong_tags"])

        missing_tags = parse_skills(row["missing_tags"])

        # PATTERN 1:
        # Approved skills predicted without textual support

        unsupported = [
            skill for skill in wrong_tags
            if skill.lower() in approved_lower
        ]

        if unsupported:

            errors.append({

                "jd_id": jd_id,

                "title": title,

                "pattern": "Unsupported Skill Predictions",

                "skills": "; ".join(unsupported),

                "explanation":
                    "The model predicted approved skills "
                    "that were not supported by the job description."

            })

        # PATTERN 2:
        # Predictions outside the approved taxonomy

        out_of_taxonomy = [
            skill for skill in wrong_tags
            if skill.lower() not in approved_lower
        ]

        if out_of_taxonomy:

            errors.append({

                "jd_id": jd_id,

                "title": title,

                "pattern": "Out-of-Taxonomy Predictions",

                "skills": "; ".join(out_of_taxonomy),

                "explanation":
                    "The model generated tags that do not "
                    "belong to the approved skill list."

            })

        # PATTERN 3:
        # Missing required skills

        if missing_tags:

            errors.append({

                "jd_id": jd_id,

                "title": title,

                "pattern": "Missing Required Skills",

                "skills": "; ".join(missing_tags),

                "explanation":
                    "The model failed to identify required "
                    "skills mentioned in the job description."

            })

    error_df = pd.DataFrame(errors)

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    error_df.to_csv(
        OUTPUT_PATH,
        index=False
    )

    return error_df


def print_error_summary(error_df):

    print("\n========== ERROR ANALYSIS ==========")

    if error_df.empty:
        print("No errors found.")
        return

    # Create a copy of the error dataframe
    summary_data = error_df.copy()

    # Count individual incorrect skills
    summary_data["skill_count"] = (
        summary_data["skills"].apply(
            lambda x: len(parse_skills(x))
        )
    )

    # Group errors by failure pattern
    summary = summary_data.groupby("pattern").agg(

        error_count=("skill_count", "sum"),

        affected_jobs=("jd_id", "nunique")

    )

    print(summary)

    print("\n========== EXAMPLES ==========")

    for pattern in error_df["pattern"].unique():

        subset = error_df[
            error_df["pattern"] == pattern
        ]

        print("\nPattern:", pattern)

        print("Example JD IDs:")

        print(subset["jd_id"].head(3).tolist())

        for _, row in subset.head(3).iterrows():

            print(
                row["jd_id"],
                "->",
                row["skills"]
            )


if __name__ == "__main__":

    results = analyze_errors()

    print_error_summary(results)

    print("\nError analysis saved successfully!")

    print("Output:", OUTPUT_PATH)