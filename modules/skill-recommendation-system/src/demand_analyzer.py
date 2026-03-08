import pandas as pd


def load_demand_data():

    df = pd.read_csv("datasets/skill_demand.csv")

    return df


def rank_skills_by_demand(skills):

    df = load_demand_data()

    ranked = []

    for skill in skills:

        row = df[df["skill"] == skill]

        if not row.empty:

            score = row.iloc[0]["demand_score"]

        else:

            score = 50

        ranked.append((skill, score))

    ranked.sort(key=lambda x: x[1], reverse=True)

    return ranked


if __name__ == "__main__":

    skills = ["Machine Learning", "SQL", "Deep Learning", "Docker"]

    ranked = rank_skills_by_demand(skills)

    print("\nSkills ranked by industry demand:\n")

    for skill, score in ranked:

        print(skill, "→ Demand Score:", score)