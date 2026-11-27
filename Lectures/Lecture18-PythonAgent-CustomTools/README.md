# Lecture 18 — Python Agent: Custom Tools & Model Fallback

## Kya Parha

- **Multiple Tools** — ek se zyada tools dena, AI khud sahi wala choose karta hai
- **Model Fallback Chain** — agar ek model busy (503) ho, doosre model pe switch karna

## Code Walkthrough (`main.py`)

- `get_weather(city)` — real API call (Open-Meteo) se shehar ka temperature
- `calculate_shipping(weight_kg)` — pure Python logic, koi API nahi
- `generate_with_fallback()` — `MODELS` list ke har model ko try karta hai; agar status code `429/500/502/503/504` ho (temporary error), retry karta hai; warna agle model pe chala jata hai

Do alag prompts bhejte hain — "Karachi ka weather?" (model `get_weather` choose karega) aur "15kg shipping?" (model `calculate_shipping` choose karega) — **AI khud decide karta hai kaunsa tool sahi hai**, humne nahi bataya.

## Common Questions

**Fallback chain real companies bhi use karti hain?**
Haan — jab ek AI model busy ho, production systems chupke se doosre model pe switch kar dete hain, user ko pata bhi nahi chalta. Yeh **resilience engineering** hai, `try/except` ka ek level upar.
