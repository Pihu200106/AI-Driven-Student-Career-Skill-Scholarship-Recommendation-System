def generate_learning_roadmap(skills):

    foundation = [
        "Python",
        "Programming",
        "Statistics",
        "Linear Algebra",
        "Excel"
    ]

    core = [
        "Machine Learning",
        "SQL",
        "Data Analysis",
        "Pandas",
        "Data Visualization"
    ]

    advanced = [
        "Deep Learning",
        "TensorFlow",
        "PyTorch",
        "MLOps",
        "Docker",
        "Kubernetes"
    ]

    roadmap = {
        "Phase 1: Foundations": [],
        "Phase 2: Core Skills": [],
        "Phase 3: Advanced": []
    }

    for skill in skills:

        if skill in foundation:
            roadmap["Phase 1: Foundations"].append(skill)

        elif skill in core:
            roadmap["Phase 2: Core Skills"].append(skill)

        elif skill in advanced:
            roadmap["Phase 3: Advanced"].append(skill)

        else:
            roadmap["Phase 2: Core Skills"].append(skill)

    return roadmap


if __name__ == "__main__":

    skills = [
        "Machine Learning",
        "Deep Learning",
        "SQL",
        "Statistics",
        "TensorFlow"
    ]

    roadmap = generate_learning_roadmap(skills)

    print(roadmap)