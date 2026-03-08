from career_predictor import get_top_careers, get_missing_skills
from roadmap_generator import generate_learning_roadmap


def run_ai_pipeline(user_skills):

    # Step 1: Predict careers
    careers = get_top_careers(user_skills)

    results = []

    for career, score in careers:

        # Step 2: Find missing skills
        missing_skills = get_missing_skills(career, user_skills)

        # Step 3: Generate roadmap
        roadmap = generate_learning_roadmap(missing_skills)

        results.append({
            "career": career,
            "match_score": round(score * 100, 2),
            "missing_skills": missing_skills,
            "roadmap": roadmap
        })

    return results


if __name__ == "__main__":

    user_skills = ["Python", "Machine Learning", "Statistics"]

    output = run_ai_pipeline(user_skills)

    for result in output:

        print("\nCareer:", result["career"])
        print("Match:", result["match_score"], "%")

        print("Missing Skills:", result["missing_skills"])

        print("Learning Roadmap:", result["roadmap"])