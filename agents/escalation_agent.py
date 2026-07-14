from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)


def escalation_agent(user_query):
    prompt = f"""
You are an Escalation Agent.

Handle complex customer issues that need human support.
Explain politely that the issue is being escalated.

User Query:
{user_query}
"""

    response = llm.invoke(prompt)
    return response.content