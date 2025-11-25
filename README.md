# 🏫 School WhatsApp FAQ Chatbot

A fully functional, free-to-run AI Chatbot for Schools. Parents can ask questions on WhatsApp, and the bot answers instantly using the school's FAQ database.

## 📂 Folder Structure
```
School_WhatsApp_Chatbot/
├── app.py                 # Streamlit UI (For Admin/Testing)
├── webhook.py             # Backend Server (For WhatsApp Connection)
├── rag_engine.py          # AI Brain (ChromaDB + Groq)
├── school_faq.csv         # Questions & Answers Data
├── requirements.txt       # Python Libraries
├── packages.txt           # System Libraries
├── Procfile               # Deployment Config for Render
└── .env.example           # API Keys Template
```

---

## 🚀 Setup Guide (English)

### 1. Prerequisites
- **GitHub Account** (Free)
- **Groq API Key** (Free at console.groq.com)
- **Gupshup Account** (Free Sandbox)
- **Streamlit Cloud Account** (Free)
- **Render Account** (Free)

### 2. Upload to GitHub (Manual)
Since Git is not installed in this environment, please follow these steps:
1. Create a new repository on GitHub.com named `school-faq-whatsapp-bot`.
2. Upload all the files in the `School_WhatsApp_Chatbot` folder to that repository.
   - You can drag and drop them on the GitHub website.
   - Or use GitHub Desktop if you have it.

### 3. Local Installation
1. Install Python.
2. Open Terminal/Command Prompt in this folder.
3. Run: `pip install -r requirements.txt`
4. Create `.env` file and add your API Keys (see `.env.example`).
5. Run Test UI: `streamlit run app.py`

---

## 🌐 Deployment Guide

### Part A: Deploy UI (Streamlit Cloud)
1. Upload this folder to GitHub.
2. Go to **share.streamlit.io**.
3. Connect GitHub and select this repo.
4. Main file: `app.py`.
5. In "Advanced Settings", add your `GROQ_API_KEY` in Secrets.
6. Click **Deploy**.

### Part B: Deploy Backend (Render) - For WhatsApp
1. Go to **render.com** -> New -> Web Service.
2. Connect GitHub repo.
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `uvicorn webhook:app --host 0.0.0.0 --port $PORT`
5. Add Environment Variables: `GROQ_API_KEY`, `GUPSHUP_API_KEY`, `GUPSHUP_SRC_NAME`.
6. Click **Deploy**. Copy the URL (e.g., `https://my-bot.onrender.com`).

---

## 📱 WhatsApp Connection (Gupshup)
1. Go to **Gupshup.io** -> WhatsApp Dashboard.
2. Create a generic app (Sandbox).
3. Scan the QR code to connect your phone.
4. In **Callback URL**, paste your Render URL + `/webhook` (e.g., `https://my-bot.onrender.com/webhook`).
5. Send "Hi" from your phone to the Sandbox number. The bot should reply!

---

## 🇵🇰 Real-Life Explanation (Urdu - Class One Level)

**Yeh Project Kya Hai?**
Yeh ek "School Ka Munshi" hai jo WhatsApp par parents ke sawalon ka jawab khud deta hai. Jaise "School kab khulega?", "Fees kitni hai?".

**Kaise Kaam Karta Hai?**
1. **Brain (Dimagh)**: Humne `rag_engine.py` mein school ki sari maloomat (FAQ) daal di hai.
2. **Kaan (Ears)**: `webhook.py` WhatsApp se message sunta hai.
3. **Zuban (Mouth)**: Phir yeh Groq AI (jo ke ek bohot tez computer dimagh hai) se pooch kar jawab wapas bhejta hai.

**Aap Ko Kya Karna Hai?**
Bas `school_faq.csv` file mein apne school ke sawal jawab likh dein. Code khud ba khud unko parh lega.

**Free Kyun Hai?**
- **Groq**: Filhal free hai aur bohot tez hai.
- **Streamlit/Render**: Free hosting dete hain.
- **WhatsApp Sandbox**: Testing ke liye free hai.

---

## 🛠 Auto-Fix Mode
If you see an error:
1. Check `requirements.txt` is installed.
2. Check `.env` has correct API Keys.
3. Ensure `school_faq.csv` is not empty.
