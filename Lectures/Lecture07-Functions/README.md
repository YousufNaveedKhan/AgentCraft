# Lecture 07 — Functions

## Kya Parha

- **`def`, parameters, return values, default parameters, docstrings**
- **"One Function, One Job"** principle — Lecture06 ke user-processing code ko chhote functions mein todna
- **`try`/`except`** — risky operations (jaisa division) ko safe banana
- **`*args`** — jitne bhi arguments diye jayein, sab accept karna

## Code Walkthrough (`main.py`)

1. `say_hello()` aur `greet(name, greeting="Hello")` — basic functions, default parameter
2. `is_adult(user)` + `summarize_users(users)` — Lecture06 ke data ko functions mein refactor kiya, adults/minors count kiya
3. `get_percentage(obtained, total)` — `try/except` se `ZeroDivisionError` safe kiya
4. `add_number(*args)` — `*args` se flexible number of inputs

## Common Mistakes

- Function ka naam Python ke built-in naam se match kar dena (jaisa `sum`) — isse built-in function **shadow/overwrite** ho jata hai aur ajeeb errors aate hain. Isi liye yahan function ka naam `add_number` rakha gaya, `sum` nahi.
- `try/except` ke bina risky operations likhna — ek bhi bad input poora program crash kar deta hai.

## Common Questions

**Yeh functions aage kaam kahan aayenge?**
Yehi "chhota, single-purpose function" pattern seedha **AI Agent Tools** (Lecture17-18) ka buniyad hai — Agent ko diye jane wale tools bhi bilkul aise hi likhe jate hain.
