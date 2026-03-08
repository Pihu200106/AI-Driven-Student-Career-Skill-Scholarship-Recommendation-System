import pandas as pd


def load_difficulty():

    df = pd.read_csv("datasets/skill_difficulty.csv")

    return df


def estimate_learning_time(skills):

    df = load_difficulty()

    roadmap = []

    for skill in skills:

        row = df[df["skill"] == skill]

        if not row.empty:

            difficulty = row.iloc[0]["difficulty"]
            weeks = row.iloc[0]["weeks"]

        else:

            difficulty = "Intermediate"
            weeks = 4

        roadmap.append({
            "skill": skill,
            "difficulty": difficulty,
            "weeks": weeks
        })

    return roadmap


if __name__ == "__main__":

    skills = ["Machine Learning", "Deep Learning", "SQL"]

    roadmap = estimate_learning_time(skills)

    for item in roadmap:

        print(
            item["skill"],
            "| Difficulty:", item["difficulty"],
            "| Estimated:", item["weeks"], "weeks"
        )