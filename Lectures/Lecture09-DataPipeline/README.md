# Lecture 09 — Data Pipeline (Modules + Mini Project)

## Kya Parha

- **Modules & Imports** — code ko alag files mein todna aur `import` karna
- **Mini Data Pipeline** — CSV padhna → functions se process karna → JSON + summary report banana

## Files

- `utils/basic.py` — ek simple `greet()` function (modules ka intro)
- `utils/utils.py` — `calculate_percentage()`, `get_status()`
- `app.py` — `basic.py` se `greet()` import kar ke dikhata hai modules kaise kaam karte hain
- `main.py` — asal pipeline: `files/students.csv` padhta hai, har student ka percentage/status nikalta hai, `files/students.json` mein save karta hai, aur `files/summary.txt` mein ek chhota report likhta hai

## Code Walkthrough

`process_students()` CSV ke har row ko `calculate_percentage()` aur `get_status()` se process karta hai. `write_summary()` Pass/Fail ka total count likhta hai — yeh traceability ke liye hai.

## Common Questions

**Yeh pipeline aage kis kaam aayegi?**
Yehi exact pattern (ingest → process → store) **Project1/Capstone** ka core ban jata hai — bas aage isme AI classification aur notification steps add honge (Lecture13-14).
