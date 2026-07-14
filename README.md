🤖 Multi-Agent Customer Support AI

A Multi-Agent AI application built using Python, LangGraph, LangChain, Groq Llama 3.3, Streamlit, and SQLite. The application classifies customer support queries and routes them to the appropriate AI agent.

🚀 Features

- Multi-Agent architecture using LangGraph
- Router Agent for intelligent request classification
- Billing Support Agent
- Technical Support Agent
- Escalation Agent
- Streamlit web interface
- Chat history
- Clear Chat option
- Unique Ticket ID generation
- SQLite database for storing support tickets
- Support Dashboard with ticket statistics

🛠️ Technologies Used

- Python 3.11
- Streamlit
- LangGraph
- LangChain
- Groq (Llama 3.3 70B)
- SQLite
- python-dotenv

📁 Project Structure

multi_agent_customer_support/
│── agents/
│── database/
│── utils/
│── app.py
│── requirements.txt
│── .env
│── .gitignore
│── README.md

▶️ Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies:

pip install -r requirements.txt

4. Create a ".env" file:

GROQ_API_KEY=your_api_key

5. Run the application:

streamlit run app.py

📊 Sample Workflow

User Query → Router Agent → Billing / Technical / Escalation Agent → AI Response → SQLite Database → Dashboard

🔮 Future Improvements

- Conversation memory
- Ticket search
- Export tickets to CSV
- Admin dashboard
- Additional support agents
- Tool calling
- Human-in-the-loop approval

👩‍💻 Author

Hemalatha Thamatam