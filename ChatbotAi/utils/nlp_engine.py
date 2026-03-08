import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer


class NLPChatbot:

    def __init__(self):

        # Load dataset
        self.data = pd.read_csv("data/career_qa.csv")

        self.questions = self.data["question"].tolist()
        self.answers = self.data["answer"].tolist()

        # Load semantic model
        self.model = SentenceTransformer('all-MiniLM-L6-v2')

        # Encode dataset questions
        self.question_embeddings = self.model.encode(
            self.questions,
            convert_to_numpy=True
        )


    def get_response(self, user_query):

        # Encode user query
        query_embedding = self.model.encode(
            user_query,
            convert_to_numpy=True
        )

        # Compute similarity
        similarities = np.dot(self.question_embeddings, query_embedding)

        best_index = np.argmax(similarities)

        best_score = similarities[best_index]

        # If similarity too low
        if best_score < 0.4:

            return """
I'm not sure about that yet.

You can ask me about:
• careers after BCA/BTech
• tech skills
• scholarships
• resumes
• internships
"""

        return self.answers[best_index]