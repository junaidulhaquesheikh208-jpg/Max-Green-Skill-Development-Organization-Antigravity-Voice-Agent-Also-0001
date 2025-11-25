from fastapi import FastAPI, Request, Form
from rag_engine import ask_bot
import uvicorn
import os
import requests
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

def send_whatsapp_message(destination, message):
    """
    Sends a message back to the user via Gupshup API.
    """
    apikey = os.getenv("GUPSHUP_API_KEY")
    src_name = os.getenv("GUPSHUP_SRC_NAME")
    
    if not apikey or not src_name:
        print("Error: GUPSHUP_API_KEY or GUPSHUP_SRC_NAME not set.")
        return

    url = "https://api.gupshup.io/sm/api/v1/msg"
    headers = {
        "apikey": apikey,
        "Content-Type": "application/x-www-form-urlencoded"
    }
    data = {
        "channel": "whatsapp",
        "source": src_name,
        "destination": destination,
        "message": message,
        "src.name": src_name
    }
    
    try:
        response = requests.post(url, headers=headers, data=data)
        print(f"Gupshup Response: {response.text}")
    except Exception as e:
        print(f"Error sending message: {e}")

@app.get("/")
def home():
    return {"status": "running", "message": "School Chatbot Backend is Active"}

@app.post("/webhook")
async def whatsapp_webhook(request: Request):
    """
    Receives incoming messages from Gupshup.
    """
    user_msg = ""
    sender_number = ""

    try:
        # Gupshup usually sends Content-Type: application/x-www-form-urlencoded
        form_data = await request.form()
        
        # Check for different payload structures
        if 'payload' in form_data:
            # Sometimes it's a JSON string inside a form field named 'payload'
            import json
            payload = json.loads(form_data['payload'])
            if 'payload' in payload and 'text' in payload['payload']:
                user_msg = payload['payload']['text']
            if 'sender' in payload and 'phone' in payload['sender']:
                sender_number = payload['sender']['phone']
        else:
            # Standard form fields
            user_msg = form_data.get('text') or form_data.get('message') or form_data.get('content')
            sender_number = form_data.get('source') or form_data.get('from') or form_data.get('mobile')

        if not user_msg:
            # Try raw JSON if form data failed
            try:
                json_data = await request.json()
                if 'payload' in json_data and 'payload' in json_data['payload']:
                    user_msg = json_data['payload']['payload']['text']
                if 'payload' in json_data and 'source' in json_data['payload']:
                    sender_number = json_data['payload']['source']
            except:
                pass

    except Exception as e:
        print(f"Error parsing webhook: {e}")
        return {"status": "error", "message": str(e)}

    if not user_msg:
        print("No text found in webhook payload")
        return {"status": "ignored"}

    print(f"Received from {sender_number}: {user_msg}")
    
    # Get Answer from RAG Engine
    bot_response = ask_bot(user_msg)
    
    # Send Reply
    if sender_number:
        send_whatsapp_message(sender_number, bot_response)
    
    return {"status": "success", "reply": bot_response}

if __name__ == "__main__":
    # For local testing
    uvicorn.run(app, host="0.0.0.0", port=8000)
