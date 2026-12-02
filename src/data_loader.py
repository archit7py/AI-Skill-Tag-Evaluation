import pandas as pd
from pathlib import Path


# Get project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset paths
JOBS_PATH = BASE_DIR / "data" / "job-descriptions-tagged.csv"
SKILLS_PATH = BASE_DIR / "data" / "skill-list.csv"


def load_data():

    # Load job descriptions
    jobs = pd.read_csv(JOBS_PATH)

    # Load approved skills
    skills = pd.read_csv(SKILLS_PATH)

    return jobs, skills


def inspect_data(jobs, skills):

    print("\n========== JOB DATASET ==========")

    print("Shape:", jobs.shape)

    print("\nColumns:")
    print(jobs.columns.tolist())

    print("\nFirst 5 records:")
    print(jobs.head())

    print("\nMissing values:")
    print(jobs.isnull().sum())

    print("\n========== SKILL DATASET ==========")

    print("Shape:", skills.shape)

    print("\nApproved Skills:")
    print(skills["skill"].tolist())

    print("\nTotal Approved Skills:", len(skills))


if __name__ == "__main__":

    jobs, skills = load_data()

    inspect_data(jobs, skills)