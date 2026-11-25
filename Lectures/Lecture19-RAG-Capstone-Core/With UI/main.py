from datetime import date
import os
from pathlib import Path

import numpy as np
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv(dotenv_path=Path(__file__).with_name(".env"))

KNOWLEDGE_BASE = [
    "AgentCraft classes Monday, Wednesday, Friday, 5 PM to 7 PM tak hoti hain.",
    "Final Capstone Project 30 November 2026 tak Github par submit karna hai.",
    "Course mein 3 major projects hain: Lead Triage Pipeline, AI Agent with Tools, aur Final Capstone.",
    "Yeh course Aptech gulshan 2 mein Senior Faculty Sir Yousuf ne parhaya hai.",
    "Secrets or API keys env file m humesha store kya hai or kabhi bhi GitHub pr upload nahin kiya.",
    "Har project Github par alag repo mein hona chahiye, or saath mein uski README bhi honi chahiye.",
]

st.set_page_config(
    page_title="AgentCraft Assistant",
    page_icon="🤖",
    layout="centered",
)

st.markdown(
    """
    <style>
        .block-container { max-width: 860px; padding-top: 2.5rem; }
        [data-testid="stChatMessage"] {
            border: 1px solid rgba(128, 128, 128, 0.18);
            border-radius: 16px;
            padding: 1rem 1.1rem;
        }
        [data-testid="stChatInput"] {
            border-radius: 16px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource
def get_client(api_key: str):
    return genai.Client(api_key=api_key)


@st.cache_resource
def get_knowledge_embeddings(api_key: str):
    client = get_client(api_key)
    return tuple(
        get_embedding(client, document) for document in KNOWLEDGE_BASE
    )


def get_embedding(client, text: str) -> np.ndarray:
    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text,
    )
    return np.array(result.embeddings[0].values)


def retrieve_context(query: str, client, kb_embeddings: tuple) -> str:
    query_embedding = get_embedding(client, query)
    scores = [
        np.dot(query_embedding, document_embedding)
        / (np.linalg.norm(query_embedding) * np.linalg.norm(document_embedding))
        for document_embedding in kb_embeddings
    ]
    top_indices = np.argsort(scores)[-2:][::-1]
    return "\n".join(KNOWLEDGE_BASE[index] for index in top_indices)


def check_deadline_status() -> str:
    """Return the number of days until the capstone submission deadline."""
    deadline = date(2026, 11, 30)
    days_left = (deadline - date.today()).days
    return f"Capstone deadline mein {days_left} din baaki hain"


def create_chat_session(client):
    return client.chats.create(
        model="gemini-3.5-flash-lite",
        config=types.GenerateContentConfig(
            tools=[check_deadline_status],
            system_instruction=(
                "Tum AgentCraft k official AI Assistant ho. Diye gaye content "
                "or tools waghera k hisaab se jawab do or iske ilawa agar pata "
                "na ho tou saaf keh do."
            ),
        ),
    )


api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    st.error(
        "GEMINI_API_KEY nahi mili. Lecture folder ki `.env` file mein apni "
        "Gemini API key set karke app dobara chalayen."
    )
    st.stop()

client = get_client(api_key)

if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []
if "chat_session" not in st.session_state:
    st.session_state.chat_session = create_chat_session(client)

with st.sidebar:
    st.title("AgentCraft")
    st.caption("Course ka RAG-powered AI assistant")
    st.metric("Capstone deadline", "30 Nov 2026")
    st.divider()
    if st.button("Nayi conversation", use_container_width=True):
        st.session_state.conversation_history = []
        st.session_state.chat_session = create_chat_session(client)
        st.rerun()

st.title("🤖 AgentCraft Assistant")
st.markdown(
    "Course, projects aur capstone ke baare mein poochhein. "
    "Main course knowledge aur deadline tool se jawab deta hoon."
)
st.caption("Roman Urdu ya English mein apna sawal likhein.")

if not st.session_state.conversation_history:
    with st.chat_message("assistant"):
        st.markdown(
            "Assalam-o-alaikum! Main AgentCraft ka assistant hoon. "
            "Course ya projects ke baare mein kya jaanna chahte hain?"
        )

for message in st.session_state.conversation_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Apna sawal yahan likhein..."):
    st.session_state.conversation_history.append(
        {"role": "user", "content": prompt}
    )
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Knowledge base check kar raha hoon..."):
            kb_embeddings = get_knowledge_embeddings(api_key)
            context = retrieve_context(prompt, client, kb_embeddings)
            full_message = f"Context:\n{context}\n\nSawal: {prompt}"
            response = st.session_state.chat_session.send_message(full_message)
            answer = response.text
            if not answer:
                raise RuntimeError("Gemini ne khaali response return kiya.")
        st.markdown(answer)

    st.session_state.conversation_history.append(
        {"role": "assistant", "content": answer}
    )
