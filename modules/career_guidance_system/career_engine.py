career_database = {
    "Software Developer": {
        "skills": ["Coding", "Problem Solving", "Algorithms"],
        "roadmap": [
            "Learn Python or Java",
            "Build 3 coding projects",
            "Learn Git & GitHub",
            "Do internship",
            "Create portfolio",
            "Apply for jobs"
        ]
    },

    "Designer": {
        "skills": ["Creativity", "UI/UX", "Visual Thinking"],
        "roadmap": [
            "Learn Figma or Photoshop",
            "Study UI/UX basics",
            "Design 5 mock projects",
            "Build Behance portfolio",
            "Freelance or internship",
            "Apply for design roles"
        ]
    },

    "Data Analyst": {
        "skills": ["Excel", "SQL", "Data Analysis"],
        "roadmap": [
            "Learn Excel advanced",
            "Learn SQL & Python",
            "Practice datasets",
            "Build dashboard projects",
            "Internship",
            "Apply for analyst roles"
        ]
    },

    "Marketing Specialist": {
        "skills": ["Communication", "Social Media", "Strategy"],
        "roadmap": [
            "Learn digital marketing",
            "Study branding basics",
            "Run social media campaigns",
            "Internship",
            "Create marketing portfolio",
            "Apply for marketing jobs"
        ]
    }
}

def recommend_all_careers(scores):
    logic = scores["logic"]
    creative = scores["creative"]
    tech = scores["tech"]
    comm = scores["communication"]

    recommended = []

    if tech + logic >= 6:
        recommended.append("Software Developer")

    if creative >= 4:
        recommended.append("Designer")

    if logic >= 4:
        recommended.append("Data Analyst")

    if comm >= 4:
        recommended.append("Marketing Specialist")

    if not recommended:
        recommended = list(career_database.keys())

    return recommended, career_database
