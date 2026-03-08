import pandas as pd

def load_career_skills():

    df = pd.read_csv("data/career_skills.csv")

    return df


def load_courses():

    df = pd.read_csv("data/courses.csv")

    return df

if __name__ == "__main__":

    data = load_career_skills()

    print(data.head())