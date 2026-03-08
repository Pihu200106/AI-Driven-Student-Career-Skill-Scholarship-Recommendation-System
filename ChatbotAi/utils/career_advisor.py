import pandas as pd


class CareerAdvisor:

    def __init__(self):

        self.data = pd.read_csv("data/career_paths.csv")

    def recommend_career(self, user_skills):

        user_skills = user_skills.lower().split()

        best_match = None
        best_score = 0

        for _, row in self.data.iterrows():

            skills = row["required_skills"].split()

            score = len(set(user_skills) & set(skills))

            if score > best_score:
                best_score = score
                best_match = row

        if best_match is None:
            return "Please enter some skills so I can recommend careers."

        return f"""
🎯 Recommended Career: {best_match['career']}

📌 Description:
{best_match['description']}

🧠 Important Skills:
{best_match['required_skills']}
"""