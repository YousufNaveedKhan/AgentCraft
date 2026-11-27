# Lecture 20 — Discord Bot + Document-Based RAG

Course ka aakhri lecture — Lecture19 ke Agent ko ek real interface (Discord) deta hai, aur knowledge base ab hardcoded list ki jagah **asal HTML/PDF files** se aati hai.

## Kya Naya Hai

- **Document Ingestion** — `BeautifulSoup` se HTML, `pdfplumber` se PDF ka text nikalna
- **Chunking** — lamba text chhote tukdon mein todna (`chunk_text()`), taake embeddings precise bane
- **Discord Bot** — WebSocket-based, real-time, interactive (Webhook se alag — neeche dekhein)

## Webhook vs Bot — Zaroori Farq

- **Discord Bot (yahan use hua)** — WebSocket se "logged in" rehta hai, messages sunta hai, reply karta hai — do-tarfa (two-way).
- **Discord Webhook** — sirf ek URL jahan POST kar ke ek-tarfa (one-way) message bheja ja sakta hai, interactive nahi.

Chunke humein user ka sawal "sunna" hai, **Bot chahiye tha, Webhook nahi**.

## Setup

1. [discord.com/developers/applications](https://discord.com/developers/applications) pe Application + Bot banayein, Token nikalein (`.env` → `DISCORD_BOT_TOKEN`)
2. **Message Content Intent** ON karein (Bot settings mein) — bina iske `message.content` khali aayega
3. OAuth2 → URL Generator se invite link banayein (scope: `bot`, permissions: Send Messages, Read Message History)
4. Bot ko apne server mein invite karein

## Code Walkthrough (`bot.py`)

`data/about_me.html` aur `data/cv_summary.pdf` se text nikal kar, chunk kar ke, ek hi `knowledge_base` banayi gayi hai. Baaki RAG pipeline (embeddings, retrieval, tool, memory) Lecture19 jaisa hi hai — `get_agent_response()` function Discord ke `on_message` event se connect hota hai.

```bash
pip install discord.py beautifulsoup4 pdfplumber google-genai python-dotenv numpy
python bot.py
```

## Common Mistakes

- Message Content Intent on na karna — bot message receive to karta hai, lekin content padh nahi pata.
- Bot ko server mein invite karna bhool jana — code chalta hai, lekin bot kahin "dikhta" nahi.

## "One Backend, Many Interfaces"

Yehi `get_agent_response()` function console mein, Streamlit mein, aur ab Discord mein — teeno jagah **bina badle** kaam kar raha hai. Yeh professional software architecture ka asal sabak hai: logic alag, interface alag.
