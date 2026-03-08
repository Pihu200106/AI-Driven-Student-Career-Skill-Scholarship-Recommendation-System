from database import get_scholarships


def recommend_scholarships(gender=None, keyword=None):

    df = get_scholarships()

    results = df.copy()

    # Filter by gender
    if gender:
        results = results[
            (results["gender"].str.lower() == gender.lower()) |
            (results["gender"].str.lower() == "all")
        ]

    # Filter by keyword in eligibility
    if keyword:
        results = results[
            results["eligibility"].str.lower().str.contains(keyword.lower())
        ]

    return results