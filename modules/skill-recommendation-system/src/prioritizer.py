def prioritize_skills(skills):

    high_priority = [
        "Python",
        "Statistics",
        "Data Structures",
        "Programming",
        "Excel"
    ]

    medium_priority = [
        "Machine Learning",
        "SQL",
        "Pandas",
        "Data Analysis",
        "SEO",
        "Content Marketing"
    ]

    advanced_priority = [
        "Deep Learning",
        "MLOps",
        "TensorFlow",
        "Docker"
    ]

    result = []

    for skill in skills:

        if skill in high_priority:
            level = "High"

        elif skill in medium_priority:
            level = "Medium"

        elif skill in advanced_priority:
            level = "Advanced"

        else:
            level = "Medium"

        result.append({
            "skill": skill,
            "priority": level
        })

    return result


if __name__ == "__main__":

    skills = [
        "Machine Learning",
        "Deep Learning",
        "SQL",
        "Statistics"
    ]

    prioritized = prioritize_skills(skills)

    print(prioritized)