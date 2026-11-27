# Lecture 19 — RAG + Memory (Capstone Core)

Yeh course ka sabse bara practical hai — **RAG + Tools + Memory** ek hi Agent mein, jo Final Capstone ka starting template bhi hai.

## RAG Architecture

```
Documents → Embeddings → Cosine Similarity Search → Context Injection → AI Response
```

| Step | Function |
|---|---|
| Documents | `knowledge_base` list |
| Embeddings | `get_embedding()` — text ko numbers (vector) mein convert karna |
| Similarity Search | `retrieve_context()` — query se sabse relevant document dhoondna |
| Memory | `chat = client.chats.create(...)` — multi-turn conversation |
| Tool | `check_deadline_status()` — capstone deadline tak din count karna |

## Do Versions

- **`Without UI/`** — console-based interactive loop (`input()`/`print()`)
- **`With UI/`** — Streamlit web interface, same backend logic, sidebar + styling ke sath

## Common Questions

**RAG mein "chunking" kahan hai?**
Yahan knowledge base pehle se chhote facts ki shape mein hai, is liye alag se chunking nahi ki. Agar bara document (PDF/HTML) ho, usay pehle chhote tukdon mein todna parta hai (Lecture20 mein dikhaya gaya).

**Memory kaam kaise karti hai?**
`chat` object khud conversation history save rakhta hai — doosra sawal pehle se "connected" hota hai, bina humein purani baatein dobara bheje.
