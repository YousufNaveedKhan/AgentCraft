# Lecture 12 — Webhooks & Email Notifications

## Kya Parha

- **Polling vs Webhook (Pull vs Push)** — khud baar baar check karna vs doosra system khud bata de
- **Outbound Notification** — Gmail (SMTP) se email bhejna, jab koi condition true ho

**Note:** Telegram Pakistan mein block hone ki wajah se Email ko primary notification channel banaya gaya (curriculum ka hi listed alternative — Gmail/SMTP).

## Code Walkthrough (`main.py`)

`notify(subject, message, to_email)` function Gmail ka SMTP server use kar ke email bhejta hai. Email aur password `.env` se load hote hain (`EMAIL_ADDRESS`, `EMAIL_APP_PASSWORD`) — Gmail ka normal password nahi, balke **App Password** (2-Step Verification on kar ke generate hota hai).

## Common Mistakes

- Gmail ka normal account password use karna — kaam nahi karega, App Password hi chahiye.
- `.env` file ko GitHub pe push kar dena — real credentials expose ho jate hain.

## Common Questions

**Yeh asal "webhook" hai?**
Technically nahi — webhook ek HTTP mechanism hai jahan koi doosra system humein push karta hai. Email (SMTP) ek alag protocol hai. Lekin dono ka **role same hai**: event hone par, bina insaan ke polling kiye, automatic notification jana.
