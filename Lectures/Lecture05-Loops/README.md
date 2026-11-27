# Lecture 05 — Loops

## Kya Parha

- **`for` loop + `range()`** — repetition, sum calculate karna, multiplication table
- **`while` loop** — condition-based repetition
- **`break` / `continue`** — loop ko rokna ya ek iteration skip karna

## Code Walkthrough

### `main.py`
- `for` loop se 1-5 print kiya, phir 1-10 ka sum nikala
- Multiplication table banayi
- `while` loop se counting
- `break` se loop ek specific number pe rok diya
- `continue` se even numbers skip kiye

### `login_system.py`
Real scenario: `while` loop se login retry system — 3 attempts tak email/password check karta hai, sahi hone par `break`, warna attempts count hota rehta hai.

## Common Mistakes

- `while` loop mein counter variable (`count += 1`) likhna bhool jana — **infinite loop** ban jata hai.
- `range(1, 6)` mein 6 shamil nahi hota — yeh confusion bohot hoti hai.

## Common Questions

**`for` aur `while` mein kab kaunsa use karein?**
`for` tab jab exact count/range pata ho (jaisa 1 se 10 tak). `while` tab jab kisi condition pe depend karta ho ke loop kitni dafa chalega (jaisa login attempts).
