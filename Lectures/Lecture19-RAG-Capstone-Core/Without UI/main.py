from google import genai
from google.genai import types
import os
import numpy as np
from datetime import date
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# ---------- 1. Knowledge Base (Data Collect + Clean) ----------
knowledge_base = [
    "AgentCraft classes Monday, Wednesday, aur Friday 5 se 7 PM tak hoti hain.",
    "Final Capstone Project 30 November 2026 tak GitHub par submit karna hai.",
    "Course mein 3 major projects hain: Lead Triage Pipeline, AI Agent with Tools, aur Final Capstone.",
    "Course Aptech Gulshan 2 mein Senior Faculty Yousuf Naveed Khan parhate hain.",
    "Secrets aur API keys hamesha .env file mein rakhni hoti hain, kabhi GitHub par push nahi karni.",
    "Har project ka GitHub repo alag hona chahiye, saath ek clear README ke.",
]

# ---------- 2. Embeddings ----------
def get_embedding(text):
    """Text ko numbers (vector) mein convert karta hai."""
    result = client.models.embed_content(model="gemini-embedding-001", contents=text)
    return np.array(result.embeddings[0].values)

print("Knowledge base ko embed kiya ja raha hai...")
kb_embeddings = [get_embedding(doc) for doc in knowledge_base]

# ---------- 3. Similarity Search ----------
def retrieve_context(query, top_k=2):
    """Query se sabse relevant documents dhoondta hai (Cosine Similarity)."""
    query_emb = get_embedding(query)
    scores = [
        np.dot(query_emb, doc_emb) / (np.linalg.norm(query_emb) * np.linalg.norm(doc_emb))
        for doc_emb in kb_embeddings
    ]
    top_indices = np.argsort(scores)[-top_k:][::-1]
    return "\n".join(knowledge_base[i] for i in top_indices)

# ---------- 4. Tool (Lecture17-18 se) ----------
def check_deadline_status():
    """Capstone deadline tak kitne din baqi hain, batata hai."""
    deadline = date(2026, 11, 30)
    days_left = (deadline - date.today()).days
    return f"Capstone deadline mein {days_left} din baqi hain."

# ---------- 5. Memory (Chat Session) ----------
chat = client.chats.create(
    model="gemini-3.1-flash-lite",
    config=types.GenerateContentConfig(
        tools=[check_deadline_status],
        system_instruction="Tum AgentCraft course ke official assistant ho. Sirf diye gaye context ke mutabiq jawab do, agar pata na ho tou saaf keh do."
    )
)

# ---------- 6. Interactive Agent Loop (RAG + Tools + Memory, Sab Ek Sath) ----------
print("AgentCraft Assistant tayyar hai! ('exit' likh kar band karein)\n")

while True:
    user_input = input("Aap: ")
    if user_input.lower() == "exit":
        break

    context = retrieve_context(user_input)
    full_message = f"Context:\n{context}\n\nSawal: {user_input}"

    response = chat.send_message(full_message)
    print(f"Assistant: {response.text}\n")