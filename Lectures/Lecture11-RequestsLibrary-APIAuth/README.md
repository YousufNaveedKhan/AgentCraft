# Lecture 11 — Requests Library & API Auth

## Kya Parha

- **`requests` library** — `get()` / `post()`
- **Query Parameters** — `params=` dictionary se URL ke sath filter bhejna
- **`.env` + `python-dotenv`** — secrets kabhi hardcode nahi, hamesha `.env` se load
- **Error Handling** — `try/except` + `raise_for_status()` se failed requests safe karna

## Files

| File | Kya Dikhata Hai |
|---|---|
| `01_basic_get_request.py` | Simple `GET` request, `status_code` aur `.json()` |
| `02_query_params.py` | `params={}` se query filter (`?postId=1`) |
| `03_dotenv.py` | `.env` file se secret load karna |
| `04_post_method.py` | `POST` request, `json=` se data bhejna |
| `05_error_handling.py` | Ghalat URL pe `try/except` se gracefully fail hona |

## Common Mistakes

- `.env` ko GitHub pe push kar dena — isi liye `.gitignore` mein `.env` hona zaroori hai.
- Query parameter (URL mein `?key=value`) aur Path parameter (`/users/5`) mein farq bhool jana.

## Common Questions

**Postman (Lecture10) aur yeh lecture mein farq?**
Postman manually, ek dafa test karne ke liye hai. `requests` library se Python **khud-ba-khud, repeatedly** yeh calls kar sakta hai — yehi automation ka asal maqsad hai.
