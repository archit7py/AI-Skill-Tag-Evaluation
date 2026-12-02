import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

SKILLS_PATH = BASE_DIR / "data" / "skill-list.csv"


# Load approved skills
def load_approved_skills():

    skills_df = pd.read_csv(SKILLS_PATH)

    return set(skills_df["skill"].str.strip())


# Map variations to approved skill names
SYNONYM_MAP = {

    "js": "JavaScript",

    "ml": "Machine Learning",

    "node": "Node.js",

    "postgres": "PostgreSQL",

    "excel": "Microsoft Excel",

    "financial modeling": "Financial Modelling"

}


# Normalize a single skill
def normalize_skill(skill, approved_skills):

    skill = skill.strip()

    # Case-insensitive exact matching
    for approved in approved_skills:

        if skill.lower() == approved.lower():
            return approved

    # Check synonym mapping
    normalized = SYNONYM_MAP.get(skill.lower())

    if normalized:
        return normalized

    # Skill not found in approved taxonomy
    return None


# Normalize multiple skills
def normalize_skill_list(skills, approved_skills):

    normalized_skills = []

    unmatched_skills = []

    for skill in skills:

        result = normalize_skill(skill, approved_skills)

        if result:

            normalized_skills.append(result)

        else:

            unmatched_skills.append(skill)

    return normalized_skills, unmatched_skills


if __name__ == "__main__":

    approved_skills = load_approved_skills()

    test_skills = [
        "JS",
        "ML",
        "Node",
        "Postgres",
        "Excel",
        "Python",
        "API"
    ]

    normalized, unmatched = normalize_skill_list(
        test_skills,
        approved_skills
    )

    print("Normalized Skills:", normalized)

    print("Unmatched Skills:", unmatched)