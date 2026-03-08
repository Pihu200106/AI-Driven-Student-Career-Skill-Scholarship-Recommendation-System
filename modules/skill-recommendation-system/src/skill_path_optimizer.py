import pandas as pd
from dependency_engine import expand_prerequisites


def load_dataset():

    df = pd.read_csv("datasets/career_skill_dataset.csv")

    return df


def get_career_skills(career):

    df = load_dataset()

    skills = df[df["career"] == career]["skill"].tolist()

    return skills


def generate_skill_path(career, user_skills):

    career_skills = get_career_skills(career)

    # Step 1: find missing skills
    missing_skills = list(set(career_skills) - set(user_skills))

    full_path = set()

    # Step 2: include prerequisites
    for skill in missing_skills:

        full_path.add(skill)

        prereqs = expand_prerequisites(skill)

        for p in prereqs:
            full_path.add(p)

    # remove already known skills
    final_path = list(full_path - set(user_skills))

    return final_path


if __name__ == "__main__":

    career = "AI Engineer"

    user_skills = ["Python"]

    path = generate_skill_path(career, user_skills)

    print("Recommended Learning Path:\n")

    for skill in path:
        print(skill)