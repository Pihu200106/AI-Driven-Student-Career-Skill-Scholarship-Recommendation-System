def analyze_profile(profile):
    strengths = []
    weaknesses = []

    for skill, score in profile.items():
        if score >= 7:
            strengths.append(skill)
        elif score <= 3:
            weaknesses.append(skill)

    return strengths, weaknesses


def detect_intent(question):
    q = question.lower()

    intents = {
        "career_fit": ["career", "suit", "right for me"],
        "skills": ["skill", "improve", "learn", "practice"],
        "job": ["job", "future", "demand", "hire"],
        "study": ["study", "course", "degree", "college"],
        "salary": ["salary", "money", "pay"],
        "confusion": ["confused", "doubt", "lost"],
        "switch": ["change career", "switch", "another field"],
        "motivation": ["tired", "lazy", "motivation", "burnout"]
    }

    for intent, keywords in intents.items():
        for word in keywords:
            if word in q:
                return intent

    return "general"


def chatbot_response(profile, career, question):

    strengths, weaknesses = analyze_profile(profile)
    intent = detect_intent(question)

    # --- Career fit ---
    if intent == "career_fit":
        return (
            f"{career} matches your strengths: {', '.join(strengths) if strengths else 'balanced profile'}. "
            f"To grow faster, improve: {', '.join(weaknesses) if weaknesses else 'consistency and depth'}."
        )

    # --- Skills ---
    if intent == "skills":
        if weaknesses:
            return (
                f"Focus first on your weak areas: {', '.join(weaknesses)}. "
                "Practice daily. Skills improve through repetition and projects, not theory."
            )
        return "You already have balanced skills. Now focus on advanced projects and specialization."

    # --- Job market ---
    if intent == "job":
        return (
            f"{career} has strong job demand. Employers prefer people with experience. "
            "Internships + real projects increase hiring chances more than degrees alone."
        )

    # --- Study path ---
    if intent == "study":
        return (
            "Choose study paths that build practical skills. Courses are useful only if you apply them. "
            "After every lesson, build something real."
        )

    # --- Salary ---
    if intent == "salary":
        return (
            f"Salary in {career} grows with skill, not time. "
            "Top earners are specialists who solve real problems. Focus on value creation."
        )

    # --- Confusion ---
    if intent == "confusion":
        return (
            "Confusion is part of growth. Don’t aim for perfect clarity. "
            "Take the next logical step and clarity follows action."
        )

    # --- Career switch ---
    if intent == "switch":
        return (
            "Switching careers is possible, but do it strategically. "
            "Transition by learning skills part-time before quitting your current path."
        )

    # --- Motivation ---
    if intent == "motivation":
        return (
            "Motivation is unreliable. Systems beat motivation. "
            "Create daily habits and progress happens automatically."
        )

    # --- General fallback ---
    return (
        f"As your mentor, I recommend structured progress toward {career}. "
        "Career success comes from consistent skill building, real projects, and patience."
    )
