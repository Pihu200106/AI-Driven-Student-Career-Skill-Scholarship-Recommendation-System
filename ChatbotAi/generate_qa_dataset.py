import pandas as pd
import random

topics = {
    "bca": "After BCA you can pursue careers in software development, data analysis, cybersecurity, web development or higher studies like MCA.",
    "btech": "After BTech you can become a software engineer, AI engineer, data scientist, cloud engineer or pursue higher studies like MTech or MBA.",
    "data science": "Data science involves analyzing data using Python, statistics and machine learning to extract useful insights.",
    "artificial intelligence": "AI careers include machine learning engineer, AI developer, robotics engineer and AI researcher.",
    "web development": "Web developers build websites and applications using HTML, CSS, JavaScript and frameworks like React.",
    "cybersecurity": "Cybersecurity professionals protect systems and networks from cyber attacks.",
    "cloud computing": "Cloud engineers manage infrastructure using platforms like AWS, Azure and Google Cloud.",
    "software development": "Software developers design and build applications for computers and mobile devices.",
    "data analyst": "Data analysts use tools like Excel, SQL and Python to analyze business data.",
    "resume": "A strong resume should include education, skills, projects, internships and achievements.",
    "scholarships": "Students can apply for scholarships such as NSP Scholarship, AICTE Pragati and Post Matric Scholarship.",
    "internships": "Internships provide practical industry experience and improve job opportunities.",
    "programming": "Programming skills such as Python, Java and JavaScript are valuable for many tech careers.",
}

question_templates = [
    "what is {}",
    "tell me about {}",
    "explain {}",
    "career in {}",
    "future of {}",
    "how to start {}",
    "jobs in {}",
    "skills needed for {}",
    "how to learn {}",
    "importance of {}",
    "advantages of {}",
    "benefits of {}",
]

questions = []
answers = []

for topic, answer in topics.items():
    for template in question_templates:
        questions.append(template.format(topic))
        answers.append(answer)

# duplicate with variations to reach ~500
while len(questions) < 500:
    topic = random.choice(list(topics.keys()))
    template = random.choice(question_templates)
    questions.append(template.format(topic))
    answers.append(topics[topic])

df = pd.DataFrame({
    "question": questions,
    "answer": answers
})

df.to_csv("data/career_qa.csv", index=False)

print("Dataset created with", len(df), "questions")