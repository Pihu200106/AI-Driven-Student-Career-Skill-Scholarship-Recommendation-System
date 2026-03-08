def detect_intent(text):

    text = text.lower()

    if any(word in text for word in ["email", "mail", "cold email"]):
        return "email"

    if any(word in text for word in ["skill", "skills"]):
        return "skill"

    if "scholarship" in text:
        return "scholarship"

    if any(word in text for word in ["roadmap", "career guidance", "career path"]):
        return "roadmap"

    return "chat"