Exactly there.

1. Tap *Name your file...* and type:
`app.py`

2. Tap *Enter file contents here* and paste this whole code:
import os, requests
from flask import Flask, request
import google.generativeai as genai

app = Flask(__name__)
genai.configure(api_key=os.environ["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-1.5-flash")

TOKEN = os.environ["WHATSAPP_TOKEN"]
PHONE_ID = os.environ["PHONE_NUMBER_ID"]
VERIFY = os.environ["VERIFY_TOKEN"]

@app.route("/webhook", methods=["GET"])
def verify():
    if request.args.get("hub.verify_token") == VERIFY:
        return request.args.get("hub.challenge"), 200
    return "error", 403

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()
    try:
        msg = data["entry"][0]["changes"][0]["value"]["messages"][0]
        sender = msg["from"]
        text = msg["text"]["body"]
        reply = model.generate_content(text).text
        requests.post(
            f"https://graph.facebook.com/v21.0/{PHONE_ID}/messages",
            headers={"Authorization": f"Bearer {TOKEN}"},
            json={"messaging_product":"whatsapp","to":sender,"type":"text","text":{"body":reply}}
        )
    except Exception as e:
        print(e)
    return "ok", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
3. Tap the green *Commit changes...* button at the top, then *Commit changes* again in the popup.

Send a screenshot after you commit, we'll add the second file next.
