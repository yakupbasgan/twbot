import os
import json
import requests
from flask import Flask, request, jsonify

app = Flask(_name_)

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
CHAT_ID   = os.environ.get("TELEGRAM_CHAT_ID")

def send_telegram(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": CHAT_ID, "text": text})

@app.route("/")
def home():
    return "OK", 200

@app.route("/tvhook", methods=["POST"])
def tvhook():
    data = request.data.decode("utf-8") if request.data else "(empty)"
    send_telegram("📈 TradingView Sinyali\n" + data)
    return jsonify({"status": "ok"}), 200

if _name_ == "_main_":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
