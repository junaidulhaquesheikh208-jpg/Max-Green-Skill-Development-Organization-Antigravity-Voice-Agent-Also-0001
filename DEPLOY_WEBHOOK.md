# Webhook Deployment Plan (Render/Vercel)

Since the WhatsApp connection requires a persistent backend, here is the exact deployment plan for **Render.com** (easiest & free).

## Option 1: Render (Recommended)

1. **Create Account**: Log in to [dashboard.render.com](https://dashboard.render.com/).
2. **New Web Service**: Click **New +** -> **Web Service**.
3. **Connect Repo**:
    - If you used the `auto_deploy.ps1` script, your repo is on GitHub. Connect it.
    - If not, you can choose "Public Git Repository" and use your repo URL.
4. **Settings**:
    - **Name**: `school-faq-bot`
    - **Runtime**: `Python 3`
    - **Build Command**: `pip install -r requirements.txt`
    - **Start Command**: `uvicorn webhook:app --host 0.0.0.0 --port $PORT`
5. **Environment Variables** (Scroll down to "Advanced"):
    - Key: `GROQ_API_KEY` | Value: `your_groq_key`
    - Key: `GUPSHUP_API_KEY` | Value: `your_gupshup_key`
    - Key: `GUPSHUP_SRC_NAME` | Value: `your_app_name`
6. **Deploy**: Click **Create Web Service**.
7. **Get URL**: Copy the `https://....onrender.com` URL.

## Option 2: Vercel (Alternative)

1. Install Vercel CLI: `npm i -g vercel`
2. Run `vercel` in the project folder.
3. Set `Build Command` to `pip install -r requirements.txt`.
4. Set `Output Directory` to `.`.
5. Add `vercel.json`:
   ```json
   {
     "builds": [{"src": "webhook.py", "use": "@vercel/python"}],
     "routes": [{"src": "/(.*)", "dest": "webhook.py"}]
   }
   ```
