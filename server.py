
from flask import Flask, request
import requests
import os

app = Flask(__name__)

# ====== إعدادات ======
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
TWILIO_AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN")

# ====== Webhook من Twilio ======
@app.route("/webhook", methods=["POST"])
def webhook():
    incoming_msg = request.form.get("Body", "").strip()
    from_number = request.form.get("From", "")

    if not incoming_msg:
        return "OK", 200

    # رد مؤقت (بدون ذكاء اصطناعي حالياً)
    reply = f"وصلني سؤالك 👌\n\nانت كتبت:\n{incoming_msg}"

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Message>{reply}</Message>
</Response>""", 200


@app.route("/")
def home():
    return "Server is running ✅"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
