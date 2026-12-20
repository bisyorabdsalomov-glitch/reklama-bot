import urllib.request
import json
import time
import threading
import os
from http.server import HTTPServer, BaseHTTPRequestHandler

TOKEN = "9173647609:AAFuw3uOK7Mo9m_544rfxPu7yHpQc0eQFYg"
ADMIN_ID = 7894805881
URL = "https://api." + "telegram.org/bot" + TOKEN + "/"

class PingHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot ishlayapti!")
    def log_message(self, format, *args):
        pass

def run_web():
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), PingHandler).serve_forever()

threading.Thread(target=run_web, daemon=True).start()

def send(chat_id, text):
    data = json.dumps({"chat_id": chat_id, "text": text}).encode("utf-8")
    req = urllib.request.Request(URL + "sendMessage", data=data, headers={"Content-Type": "application/json"})
    urllib.request.urlopen(req)

offset = 0
print("Bot 24/7 serverda ishga tushdi!")

while True:
    try:
        res = urllib.request.urlopen(f"{URL}getUpdates?offset={offset}&timeout=10", timeout=15)
        updates = json.loads(res.read().decode("utf-8")).get("result", [])
        for u in updates:
            offset = u["update_id"] + 1
            msg = u.get("message")
            if not msg or "text" not in msg:
                continue
            chat_id = msg["chat"]["id"]
            text = msg["text"]
            user = msg.get("from", {})
            name = user.get("first_name", "Mijoz")
            uname = f"@{user['username']}" if user.get("username") else "username yoq"
            if text == "/start":
                send(chat_id, "Assalomu alaykum! Sizga qanday yordam bera olaman?\n\nBu bot reklama joylashtirish va tarqatish uchun ishlaydi.\n\nReklama berish uchun reklama matnini shu yerga yozib yuboring:")
            else:
                send(chat_id, "Rahmat! Reklama boyicha murojaatingiz qabul qilindi. Tez orada admin siz bilan boglanadi.")
                send(ADMIN_ID, f"Yangi reklama!\nKimdan: {name} ({uname})\nMatni:\n{text}")
    except Exception as e:
        print("Xato:", e)
        time.sleep(3)
