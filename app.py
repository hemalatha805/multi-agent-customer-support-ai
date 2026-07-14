import streamlit as st
import uuid

from utils.graph import app_graph
from database.db import create_database, save_ticket, get_ticket_counts

# Create database if it doesn't exist
create_database()

st.set_page_config(page_title="Multi-Agent Customer Support AI")

st.title("🤖 Multi-Agent Customer Support AI")
counts = get_ticket_counts()

st.subheader("📊 Support Dashboard")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Tickets", counts["total"])

with col2:
    st.metric("💳 Billing", counts["billing"])

with col3:
    st.metric("🛠️ Technical", counts["technical"])

with col4:
    st.metric("👨‍💼 Escalation", counts["escalation"])

st.divider()

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if st.button("🗑️ Clear Chat"):
    st.session_state.chat_history = []
    st.rerun()

query = st.text_area("Enter your question")

if st.button("Submit"):
    if query.strip():

        ticket_id = f"TKT-{str(uuid.uuid4())[:8].upper()}"

        result = app_graph.invoke({"query": query})

        st.session_state.chat_history.append({
            "ticket_id": ticket_id,
            "query": query,
            "agent": result["category"],
            "response": result["response"]
        })

        save_ticket(
            ticket_id,
            query,
            result["category"],
            result["response"]
        )

        st.success(f"🎫 Ticket ID: {ticket_id}")

        st.subheader("Selected Agent")
        st.success(result["category"])

        st.subheader("Response")
        st.write(result["response"])

    else:
        st.warning("Please enter a question.")

st.divider()

st.subheader("💬 Chat History")

for chat in st.session_state.chat_history:
    st.markdown(f"### 🎫 {chat['ticket_id']}")
    st.markdown(f"**👤 You:** {chat['query']}")
    st.markdown(f"**🤖 {chat['agent']} Agent:**")
    st.write(chat["response"])
    st.divider()