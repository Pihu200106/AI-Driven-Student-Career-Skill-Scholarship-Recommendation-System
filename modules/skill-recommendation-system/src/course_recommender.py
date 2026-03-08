import pandas as pd


def get_courses(skills):

    df = pd.read_csv("datasets/courses_dataset.csv")

    courses = df[df["skill"].isin(skills)]

    return courses.to_dict(orient="records")