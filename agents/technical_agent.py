from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

def technical_agent(user_query):
    prompt = f"""
You are a Technical Support Agent.

Answer only technical support questions clearly and professionally.

User Query:
{user_query}
"""

    response = llm.invoke(prompt)
    return response.content