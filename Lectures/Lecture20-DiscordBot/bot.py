from google import genai
from google.genai import types
import os
import numpy as np
from datetime import date
from dotenv import load_dotenv
from bs4 import BeautifulSoup
import pdfplumber
import discord

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 1. Data loading ( HTML + PDF )
def load_html(filepath):
    """Exported HTML file se plain text nikalta hai.."""
    with open(filepath, "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f.read(), "html.parser")
        return soup.get_text(separator="\n", strip=True)

def load_pdf(filepath):
    """PDF file se plain text nikalta hai.."""
    text = ""
    with pdfplumber.open(filepath) as pdf:
        for page in pdf.pages:
            text += (page.extract_text() or "") + "\n"
    return text

def chunk_text(text, chunk_size=100):
    """Lambe text ko chunks ( chote tukron ) mein torta hai.."""
    words = text.split()
    return [" ".join(words[i:i + chunk_size]) for i in range(0, len(words), chunk_size)]


# 2. Knowledge Base (HTML + PDF donoun saath)
html_text = load_html("data/about_me.html")
pdf_text = load_pdf("data/cv_summary.pdf")


knowledge_base = chunk_text(html_text, chunk_size=100) + chunk_text(pdf_text, chunk_size=100) 
print(f"Knowledge base mein {len(knowledge_base)} chunks hain..")


# 3. Embeddings
def get_embedding(text):
    """Text ko numbers (vector) mein convert karta hai."""
    result = client.models.embed_content(model="gemini-embedding-001", contents=text)
    return np.array(result.embeddings[0].values)

print("Knowledge base ko embed kiya ja raha hai...")
kb_embeddings = [get_embedding(doc) for doc in knowledge_base]

# 4. Similarity Search
def retrieve_context(query, top_k=2):
    """Query se sabse relevant documents dhoondta hai (Cosine Similarity)."""
    query_emb = get_embedding(query)
    scores = [
        np.dot(query_emb, doc_emb) / (np.linalg.norm(query_emb) * np.linalg.norm(doc_emb))
        for doc_emb in kb_embeddings
    ]
    top_indices = np.argsort(scores)[-top_k:][::-1]
    return "\n".join(knowledge_base[i] for i in top_indices)

# 5. Tools
def calculate_year_since(start_year: int):
    """Diye gaye saal se abhi tak kitne saal guzre hain isay calculate karta hai"""
    return date.today().year - start_year

# ---------- 5. Memory (Chat Session) ----------
chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        tools=[calculate_year_since],
        system_instruction="Tum Yousuf Naveed Khan k AI Agent ho.. or context k mutabiq sawalat k jawab do or uske ilawa jawab nahin doge.. or tools ka use karoge zarooratan. agar sawal context k ilawa ho tou saaf btadena."
    )
)

# 6. Backend Hook 
def get_agent_response(user_input):
    """RAG + Tools + Memory.. Sab ek saath."""
    context = retrieve_context(user_input) 
    full_message = f"Context:\n{context} \n\nSawal: {user_input}"
    response = chat.send_message(full_message)
    return response.text

# 7. Discord Bot
TOKEN = os.getenv("DISCORD_BOT_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
bot = discord.Client(intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user} ready hai.")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return 
    response = get_agent_response(message.content)
    await message.channel.send(response)

bot.run(TOKEN)