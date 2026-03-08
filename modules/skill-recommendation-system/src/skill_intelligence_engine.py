import pandas as pd

from skill_path_optimizer import generate_skill_path
from time_estimator import estimate_learning_time
from demand_analyzer import rank_skills_by_demand


# ---------------- DATA LOADERS ---------------- #

def load_courses():
    return pd.read_csv("datasets/courses_dataset.csv")


def load_certifications():
    return pd.read_csv("datasets/certifications_dataset.csv")


def load_exams():
    return pd.read_csv("datasets/exams_dataset.csv")


# ---------------- COURSE RECOMMENDER ---------------- #

def get_courses(skills):

    df = load_courses()

    courses = df[df["skill"].isin(skills)]

    return courses.to_dict(orient="records")


# ---------------- CERTIFICATION RECOMMENDER ---------------- #

def get_certifications(career):

    df = load_certifications()

    certs = df[df["career"] == career]

    return certs["certification"].tolist()


# ---------------- EXAM RECOMMENDER ---------------- #

def get_exams(career):

    df = load_exams()

    exams = df[df["career"] == career]

    return exams["exam"].tolist()


# ---------------- MAIN ENGINE ---------------- #

def generate_learning_plan(career, user_skills):

    # Step 1: Generate skill gap path
    skill_path = generate_skill_path(career, user_skills)

    # Step 2: Rank skills by industry demand
    ranked_skills = rank_skills_by_demand(skill_path)

    # Step 3: Extract ordered skills
    ordered_skills = [skill for skill, score in ranked_skills]

    # Step 4: Estimate learning difficulty and time
    roadmap = estimate_learning_time(ordered_skills)

    # Step 5: Get recommended courses
    courses = get_courses(ordered_skills)

    # Step 6: Get certifications
    certifications = get_certifications(career)

    # Step 7: Get exams
    exams = get_exams(career)

    return {
        "roadmap": roadmap,
        "courses": courses,
        "certifications": certifications,
        "exams": exams
    }


# ---------------- TEST RUN ---------------- #

if __name__ == "__main__":

    career = "AI Engineer"

    user_skills = ["Python"]

    result = generate_learning_plan(career, user_skills)

    print("\n===== LEARNING ROADMAP =====\n")

    for item in result["roadmap"]:

        print(
            item["skill"],
            "| Difficulty:", item["difficulty"],
            "| Estimated:", item["weeks"], "weeks"
        )

    print("\n===== RECOMMENDED COURSES =====\n")

    for course in result["courses"]:

        print(
            course["skill"],
            "->",
            course["course"],
            "(" + course["platform"] + ")"
        )

    print("\n===== CERTIFICATIONS =====\n")

    for cert in result["certifications"]:
        print("-", cert)

    print("\n===== RELEVANT EXAMS =====\n")

    for exam in result["exams"]:
        print("-", exam)