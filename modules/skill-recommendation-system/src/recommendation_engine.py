from skill_gap import find_skill_gap
from prioritizer import prioritize_skills
from course_recommender import recommend_courses


def generate_recommendations(career, user_skills):

    # Step 1: Find missing skills
    missing_skills = find_skill_gap(career, user_skills)

    # Step 2: Prioritize them
    prioritized = prioritize_skills(missing_skills)

    # Step 3: Recommend courses
    courses = recommend_courses(missing_skills)

    return {
        "missing_skills": missing_skills,
        "prioritized_skills": prioritized,
        "courses": courses
    }


if __name__ == "__main__":

    career = "AI Engineer"

    user_skills = ["Python"]

    result = generate_recommendations(career, user_skills)

    print(result)