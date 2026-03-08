import pandas as pd


def load_dependencies():

    df = pd.read_csv("datasets/skill_dependencies.csv")

    return df


def get_prerequisites(skill):

    df = load_dependencies()

    prereqs = df[df["skill"] == skill]["prerequisite"].tolist()

    return prereqs


def expand_prerequisites(skill):

    visited = set()
    stack = [skill]

    all_prereqs = []

    while stack:

        current = stack.pop()

        prereqs = get_prerequisites(current)

        for p in prereqs:

            if p not in visited:
                visited.add(p)
                all_prereqs.append(p)
                stack.append(p)

    return all_prereqs


if __name__ == "__main__":

    skill = "Deep Learning"

    prereqs = expand_prerequisites(skill)

    print("Prerequisites for", skill)

    print(prereqs)