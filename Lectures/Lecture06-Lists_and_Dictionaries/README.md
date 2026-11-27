# Lecture 06 — Lists & Dictionaries

## Kya Parha

- **Lists** — creation, indexing, `append()`, `remove()`, `len()`, looping
- **Dictionaries** — key-value pairs, `keys()`, `values()`, `items()`, naya key add karna
- **List of Dictionaries** — real-world records ka standard shape (jaisa users/leads)

## Code Walkthrough

### `main.py`
- Students ki list banayi, `append`/`remove` se modify kiya
- Ek student dictionary banayi, `.items()` se loop kiya
- `users` naam ki list-of-dictionaries banayi, nested loop se har user ke har key-value ko print kiya

### `student_info_directory.py`
Dynamic dictionary example — `input()` se naya key-value pair user se poochha aur dictionary mein add kiya.

## Common Mistakes

- Dictionary mein kisi aisi key ko access karna jo exist nahi karti — `KeyError` aata hai. `.get()` use karna safer hai.
- List aur Dictionary ke indexing style ka farq bhool jana (`list[0]` vs `dict["key"]`).

## Common Questions

**"List of Dictionaries" itni important kyun hai?**
Kyunke yeh exact wahi shape hai jo API responses aur JSON data mein milti hai — is course mein aage (Lecture10 onward) data hamesha isi format mein aayega.
