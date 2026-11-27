# Lecture 04 — Conditions, Input & Type Casting

## Kya Parha

- **`elif` (Ladder If-Else)** — marks ke percentage se grade (A+ se F tak) nikalna
- **`type()`** — variable ki type check karna
- **Nested If** — login system jaisa example (email aur password dono match hone chahiye)
- **`input()`** — user se data lena (hamesha `str` deta hai)
- **Type Casting** — `int(input(...))` se number mein convert karna

## Code Walkthrough (`main.py`)

1. 3 subjects ke marks se percentage nikala, `elif` chain se grade decide kiya
2. Nested `if` se ek simple login check banaya (`rPass == cPass`, phir andar `logEmail`/`logPass` match)
3. `input()` se naam liya, phir do numbers `int()` se convert kar ke add kiye

## Common Mistakes

- `input()` ka result bina `int()`/`float()` kiye arithmetic mein use karna — `str` + `str` concatenate ho jata hai, add nahi hota.
- Nested `if` mein indentation ka khayal na rakhna.

## Common Questions

**`elif` zaroori kyun hai, sirf `if` se kaam nahi chalta?**
Chalta hai, lekin har `if` apne tor pe check hota hai (independent), jabke `elif` chain mein jaise hi koi ek condition true ho, baqi check hi nahi hote — zyada efficient aur clear hai jab options ek dusre ko exclude karte hon.
