# Lecture 13 — Gemini AI API Intro

## Kya Parha

- Pehli dafa ek real AI API (Google Gemini) ko Python se call kiya
- **Structured Output** — `response_mime_type="application/json"` se AI ko force karna ke sirf JSON return kare, free-text paragraph nahi
- **Retry Logic** — AI calls kabhi fail ho sakti hain (busy server), is liye `try/except` + retry

## Code Walkthrough (`main.py`)

`classify_message(text, retries=3)` ek customer message ko Gemini se classify karwata hai — `category`, `urgency`, `reason` wapas JSON mein milta hai, jo `json.loads()` se Python dictionary ban jata hai.

**Fix note:** Is file mein ek retry-logic bug tha (`return None` galat indentation par tha, is liye loop kabhi dobara try hi nahi karta tha) — ab fix hai, `retries` parameter ke mutabiq sahi se kaam karta hai.

## Common Mistakes

- AI se mila result seedha dictionary samajh lena — asal mein woh pehle **string** hota hai, `json.loads()` se parse karna zaroori hai.
- Model ka naam deprecate ho sakta hai (jaisa pehle `gemini-2.0-flash` hua) — error message khud sahi naam bata deta hai.

## Common Questions

**Yeh "ChatGPT use karne" se alag kaise hai?**
Structured output ki wajah se — ab AI ka jawab seedha code mein (`if result["urgency"] == "High":`) use ho sakta hai, insaan ko padhna nahi parta.
