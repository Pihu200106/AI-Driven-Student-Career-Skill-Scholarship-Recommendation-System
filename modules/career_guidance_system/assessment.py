questions = [
    {"question": "I enjoy solving logical problems", "type": "logic"},
    {"question": "I like creating designs or art", "type": "creative"},
    {"question": "I enjoy working with computers", "type": "tech"},
    {"question": "I like talking and explaining things", "type": "communication"},
    {"question": "I enjoy analyzing data", "type": "logic"}
]

def calculate_scores(answers):
    scores = {"logic":0, "creative":0, "tech":0, "communication":0}

    for q, ans in zip(questions, answers):
        scores[q["type"]] += ans

    return scores
