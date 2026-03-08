import pandas as pd


def get_exams(career):

    df = pd.read_csv("datasets/exams_dataset.csv")

    exams = df[df["career"] == career]

    return exams["exam"].tolist()