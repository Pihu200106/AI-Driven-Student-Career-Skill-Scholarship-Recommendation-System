import streamlit as st

from utils.nlp_engine import NLPChatbot
from utils.career_advisor import CareerAdvisor
from utils.context_memory import ContextMemory
from utils.intent_detection import detect_intent


# Initialize AI engines
chatbot = NLPChatbot()
advisor = CareerAdvisor()
memory = ContextMemory()


def run_chatbot():

    st.title("🤖 AI Career Chatbot")
    st.write(
        "Ask me anything about careers, skills, scholarships, resumes, or career recommendations."
    )

    # ---------------- CHAT HISTORY ----------------

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    # ---------------- USER INPUT ----------------

    user_input = st.chat_input("Ask your career question...")

    if user_input:

        query = user_input.lower()

        # Save user message
        st.session_state.messages.append(
            {"role": "user", "content": user_input}
        )

        with st.chat_message("user"):
            st.write(user_input)

        # ---------------- CONTEXT UPDATE ----------------

        memory.update_context(user_input)
        context = memory.get_context()

        # ---------------- INTENT DETECTION ----------------

        intent = detect_intent(query)

        # ---------------- MODULE ROUTING ----------------

        if intent == "email":

            response = """
📧 It looks like you want **Cold Email Automation**.

Click below to open the tool.
"""

            with st.chat_message("assistant"):
                st.write(response)
                st.link_button(
                    "Open Cold Email Generator",
                    "http://localhost:3000"
                )

        elif intent == "skill":

            response = """
🧠 It looks like you want **Skill Recommendations**.

Click below to open the Skill Recommendation System.
"""

            with st.chat_message("assistant"):
                st.write(response)
                st.link_button(
                    "Open Skill Recommendation",
                    "http://localhost:8503"
                )

        elif intent == "scholarship":

            response = """
🎓 It looks like you want to explore **Scholarships**.

Click below to open the Scholarship Finder.
"""

            with st.chat_message("assistant"):
                st.write(response)
                st.link_button(
                    "Open Scholarship System",
                    "http://localhost:8504"
                )

        elif intent == "roadmap":

            response = """
🧭 It looks like you want **Career Guidance / Roadmap**.

Click below to open the Career Guidance System.
"""

            with st.chat_message("assistant"):
                st.write(response)
                st.link_button(
                    "Open Career Guidance",
                    "http://localhost:8502"
                )

        # ---------------- CAREER RECOMMENDATION ----------------

        elif "recommend career" in query or "career recommendation" in query:

            response = """
🎯 I can recommend a career based on your skills.

Please enter your skills separated by spaces.

Example:
python sql machine-learning
"""

            with st.chat_message("assistant"):
                st.write(response)

        elif any(skill in query for skill in [
            "python", "java", "html", "css", "javascript",
            "sql", "machine", "learning", "aws", "docker"
        ]):

            response = advisor.recommend_career(query)

            with st.chat_message("assistant"):
                st.write(response)

        # ---------------- CONTEXT BASED CAREER GUIDANCE ----------------

        elif "career" in query or "future" in query:

            if "education" in context:

                if context["education"] == "bca":

                    response = """
Since you are doing **BCA**, good career options include:

• Software Developer  
• Data Analyst  
• Web Developer  
• AI Engineer  
• Cybersecurity Specialist  

You can also pursue **MCA** for advanced opportunities.
"""

                elif context["education"] == "btech":

                    response = """
Since you are doing **BTech**, strong career paths include:

• Software Engineer  
• Data Scientist  
• AI Engineer  
• Cloud Engineer  
• DevOps Engineer
"""

                elif context["education"] == "bba":

                    response = """
Since you are doing **BBA**, possible careers include:

• Marketing Manager  
• Business Analyst  
• HR Manager  
• Financial Analyst  

You can also pursue **MBA** for better opportunities.
"""

                else:
                    response = chatbot.get_response(query)

            else:

                response = """
Tell me your education so I can guide you better.

Example:
I am doing BCA
"""

            with st.chat_message("assistant"):
                st.write(response)

        # ---------------- GENERAL NLP QUESTION ANSWERING ----------------

        else:

            response = chatbot.get_response(query)

            with st.chat_message("assistant"):
                st.write(response)

        # ---------------- SAVE ASSISTANT MESSAGE ----------------

        st.session_state.messages.append(
            {"role": "assistant", "content": response}
        )