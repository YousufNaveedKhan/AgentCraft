from google import genai
from google.genai import types
import os
import numpy as np
from datetime import date
from dotenv import load_dotenv
import streamlit as st

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# ========== BACKEND (Lecture19 Ka Core — RAG + Tools + Memory) ==========

knowledge_base = [
    "AgentCraft classes Monday, Wednesday, aur Friday 5 se 7 PM tak hoti hain.",
    "Final Capstone Project 30 November 2026 tak GitHub par submit karna hai.",
    "Course mein 3 major projects hain: Lead Triage Pipeline, AI Agent with Tools, aur Final Capstone.",
    "Course Aptech Gulshan 2 mein Senior Faculty Yousuf Naveed Khan parhate hain.",
    "Secrets aur API keys hamesha .env file mein rakhni hoti hain, kabhi GitHub par push nahi karni.",
    "Har project ka GitHub repo alag hona chahiye, saath ek clear README ke.",
]

def get_embedding(text):
    """Text ko numbers (vector) mein convert karta hai."""
    result = client.models.embed_content(model="gemini-embedding-001", contents=text)
    return np.array(result.embeddings[0].values)

def retrieve_context(query, top_k=2):
    """Query se sabse relevant documents dhoondta hai (Cosine Similarity)."""
    query_emb = get_embedding(query)
    scores = [
        np.dot(query_emb, doc_emb) / (np.linalg.norm(query_emb) * np.linalg.norm(doc_emb))
        for doc_emb in kb_embeddings
    ]
    top_indices = np.argsort(scores)[-top_k:][::-1]
    return "\n".join(knowledge_base[i] for i in top_indices)

def check_deadline_status():
    """Capstone deadline tak kitne din baqi hain, batata hai."""
    deadline = date(2026, 11, 30)
    days_left = (deadline - date.today()).days
    return f"Capstone deadline mein {days_left} din baqi hain."

@st.cache_resource
def setup_agent():
    """Embeddings aur chat session ek hi dafa banein (Streamlit baar baar reload karta hai)."""
    kb_embeddings = [get_embedding(doc) for doc in knowledge_base]
    chat = client.chats.create(
        model="gemini-3.8-flash",
        config=types.GenerateContentConfig(
            tools=[check_deadline_status],
            system_instruction="Tum AgentCraft course ke official assistant ho. Sirf diye gaye context ke mutabiq jawab do, agar pata na ho tou saaf keh do."
        )
    )
    return kb_embeddings, chat

kb_embeddings, chat = setup_agent()

def get_agent_response(user_input):
    """RAG + Tools + Memory — sab ek sath, UI isi function ko call karegi."""
    context = retrieve_context(user_input)
    full_message = f"Context:\n{context}\n\nSawal: {user_input}"
    response = chat.send_message(full_message)
    return response.text

# ========== FRONTEND (Streamlit UI) ==========

st.set_page_config(page_title="AgentCraft Assistant", page_icon="🤖")
st.title("🤖 AgentCraft Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Apna sawal likhein...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    response = get_agent_response(user_input)

    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.write(response)