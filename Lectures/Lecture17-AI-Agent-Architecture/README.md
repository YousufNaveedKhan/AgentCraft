# Lecture 17 — AI Agent Architecture & Function Calling

## Kya Parha

- **Agent vs Chatbot vs Workflow** — Agent khud decide karta hai kya karna hai, fixed script follow nahi karta
- **Agent Architecture:** Goal → Instructions → Reasoning → Tools → Memory → Actions → Result
- **Function/Tool Calling** — model khud function execute nahi karta, sirf bolta hai "yeh call karo", Python code asal mein chalata hai

## Code Walkthrough (`main.py`)

`get_current_time()` ek simple Python function hai. Isay `tools=[get_current_time]` se Gemini ko diya gaya. Jab prompt mein "abhi ka time" poocha gaya, Gemini khud decide karta hai ke isay yeh tool call karna chahiye (kyunke usay real-time data nahi pata) — humara code function chalata hai, result wapas AI ko jata hai, phir AI final jawab banata hai.

**Pehle try karein bina tool ke** — AI guess karega ya mana karega. Tool dene ke baad hi sahi jawab milta hai. Yehi farq Agent ko chatbot se alag karta hai.

## Common Questions

**Tool ka description itna zaroori kyun hai?**
Model **sirf docstring/description padh kar** decide karta hai kab yeh tool use karna hai — agar description vague ho, model galat ya koi tool choose hi nahi karega.
