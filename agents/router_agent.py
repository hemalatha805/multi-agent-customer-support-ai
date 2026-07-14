from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

def router_agent(user_query):
    prompt = f"""
You are a Router Agent.

Classify the user's request into ONE category only:
- Billing
- Technical
- Escalation

User Query:
{user_query}

Return only the category name.
"""

    response = llm.invoke(prompt)
    return response.content.strip()