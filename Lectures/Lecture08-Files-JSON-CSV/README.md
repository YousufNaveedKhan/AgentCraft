# Lecture 08 — Files, JSON & CSV

## Kya Parha

- **File I/O** — `open()`, `read()`, `write()`, `with` statement
- **JSON** — `json.dump()` / `json.load()`
- **CSV** — `csv.writer`, `csv.DictReader`

## Code Walkthrough

### `01_file_basics.py`
`with open(..., "w")` se file likhi, phir `"r"` mode se padh kar print kiya. `with` statement zaroori hai — file khud-ba-khud close ho jati hai.

### `02_json.py`
Ek dictionary ko `json.dump()` se file mein save kiya, phir `json.load()` se wapas padha.

### `03_csv.py`
`csv.writer` se ek CSV file banayi (header + 2 rows), phir `csv.DictReader` se padhi — har row seedha ek dictionary ban kar aati hai.

## Common Mistakes

- File ka naam ghalat likhna — `FileNotFoundError` aata hai.
- `with` statement use na karna — file close karna bhool sakte hain.

## Common Questions

**CSV aur JSON mein kab kaunsa use karein?**
CSV tabular/spreadsheet jaisa data ke liye (Excel mein khulta hai), JSON nested/complex data ke liye (APIs isi format mein jawab dete hain).
