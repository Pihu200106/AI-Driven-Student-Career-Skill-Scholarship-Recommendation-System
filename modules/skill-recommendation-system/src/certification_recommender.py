import pandas as pd


def get_certifications(career):

    df = pd.read_csv("datasets/certifications_dataset.csv")

    certs = df[df["career"] == career]

    return certs["certification"].tolist()