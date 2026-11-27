# Lecture 14 — AI Pipeline (Project1 Core)

Yeh lecture Class11 (AI Automation Pipeline) aur Class12 (Project1 Kickoff) ko ek sath jorti hai — yahan Lecture09, 11, 12, aur 13 ke sab tukde mil kar ek poori working pipeline banate hain.

## Pipeline Architecture

```
Ingest (CSV) → Validate → Classify (AI) → Store (JSON) → Notify (Email) → Log
```

## Code Walkthrough (`main.py`)

| Function | Kaam | Kis Lecture Se |
|---|---|---|
| `ingest_leads()` | CSV se leads padhna | Lecture09 |
| `validate_lead()` | Missing fields check karna | Lecture09 |
| `classify_message()` | AI se category/urgency nikalna | Lecture13 |
| `notify()` | High-urgency lead ke liye email | Lecture12 |
| `store_leads()` | JSON output | Lecture09 |
| `log_run()` | Traceability log | Naya |

**Deliberate test:** `files/leads.csv` mein ek row ka `message` khali hai — `validate_lead()` usay khud filter kar deta hai, poori pipeline crash nahi hoti.

## Yeh Hi Project1 Hai

**Smart Lead Intake & AI Triage Pipeline** — course ka pehla major project, isi code se bana hai. Poori requirement list `Projects/` folder mein (agar maujood ho) ya is README mein diye gaye table se map ki ja sakti hai.

## Common Questions

**Itne saare functions ek file mein kyun?**
Har function **ek kaam** karta hai (Lecture07 ka principle) — agar kal "store" JSON ki jagah database mein karna ho, sirf `store_leads()` badlega, baaki pipeline untouched rahegi.
