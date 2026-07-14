from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

def billing_agent(user_query):
    prompt = f"""
You are a Billing Support Agent.

Answer only billing and payment-related questions clearly and professionally.

User Query:
{user_query}
"""

    response = llm.invoke(prompt)
    return response.content