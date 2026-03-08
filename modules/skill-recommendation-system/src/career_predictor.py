import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def load_dataset():

    df = pd.read_csv("datasets/career_skill_dataset.csv")

    return df


def prepare_career_profiles(df):

    career_profiles = df.groupby("career")["skill"].apply(lambda x: " ".join(x)).reset_index()

    return career_profiles


def predict_career(user_skills):

    df = load_dataset()

    profiles = prepare_career_profiles(df)

    vectorizer = TfidfVectorizer()

    skill_matrix = vectorizer.fit_transform(profiles["skill"])

    user_vector = vectorizer.transform([" ".join(user_skills)])

    similarity = cosine_similarity(user_vector, skill_matrix)

    scores = similarity.flatten()

    results = list(zip(profiles["career"], scores))

    results.sort(key=lambda x: x[1], reverse=True)

    return results

def get_top_careers(user_skills, top_n=3):

    predictions = predict_career(user_skills)

    return predictions[:top_n]

def get_missing_skills(career, user_skills):

    df = load_dataset()

    career_skills = df[df["career"] == career]["skill"].tolist()

    missing = list(set(career_skills) - set(user_skills))

    return missing

if __name__ == "__main__":

    user_skills = ["Python", "Machine Learning", "Statistics"]

    top_careers = get_top_careers(user_skills)

    print("\nTop Career Matches:\n")

    for career, score in top_careers:

        print(f"{career} → {round(score*100,2)}% match")

        missing = get_missing_skills(career, user_skills)

        print("Missing Skills:", missing)

        print()