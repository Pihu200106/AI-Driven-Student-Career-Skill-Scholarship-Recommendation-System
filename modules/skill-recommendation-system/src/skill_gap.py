from data_loader import load_career_skills


def get_required_skills(career):

    df = load_career_skills()

    skills = df[df["career"] == career]["skill"].tolist()

    return skills


def find_skill_gap(career, user_skills):

    required_skills = get_required_skills(career)

    missing_skills = list(set(required_skills) - set(user_skills))

    return missing_skills


if __name__ == "__main__":

    career = "AI Engineer"

    user_skills = ["Python"]

    gap = find_skill_gap(career, user_skills)

    print("Missing Skills:", gap)