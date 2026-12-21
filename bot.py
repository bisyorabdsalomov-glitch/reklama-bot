import urllib.request
import json
import time
import threading
import os
from http.server import HTTPServer, BaseHTTPRequestHandler

TOKEN = "9173647609:AAHIRyVSzfL_MSFhkmlnNN45fMpFNFIu6GY"
ADMIN_ID = 7894805881
HOST = "api." + "telegram.org"
URL = f"https://{HOST}/bot{TOKEN}/"

class PingHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot ishlayapti!")
    def log_message(self, format, *args):
        pass

def keep_alive():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), PingHandler)
    server.serve_forever()

def send(chat_id, text):
    data = json.dumps({"chat_id": chat_id, "text": text}).encode("utf-8")
    req = urllib.request.Request(URL + "sendMessage", data=data, headers={"Content-Type": "application/json"})
    urllib.request.urlopen(req)

threading.Thread(target=keep_alive, daemon=True).start()

offset = 0
print("Bot Render serverida ishga tushdi! Reklama buyurtmalari kutilmoqda...")

while True:
    try:
        res = urllib.request.urlopen(f"{URL}getUpdates?offset={offset}&timeout=10")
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
            uname = f"@{user['username']}" if user.get("username") else "usernamesi yo'q"

            if chat_id == ADMIN_ID:
                reply = msg.get("reply_to_message")
                if reply and "ID:" in reply.get("text", ""):
                    try:
                        mijoz_id = int(reply["text"].split("ID:")[1].split("\n")[0].strip())
                        send(mijoz_id, f"📩 Admin javobi:\n\n{text}")
                        send(ADMIN_ID, "✅ Javobingiz mijozga yuborildi!")
                    except:
                        send(ADMIN_ID, "❌ Xatolik! Mijoz xabariga Reply qilib javob yozing.")
            else:
                if text == "/start":
                    send(chat_id, "Assalomu alaykum! 👋\n\nDo'koningiz yoki mahsulotingizni reklama qilmoqchimisiz? Reklama matni va ma'lumotlaringizni shu yerga yozib qoldiring. Tez orada admin siz bilan bog'lanadi!")
                else:
                    send(chat_id, "✅ Rahmat! Reklama bo'yicha murojaatingiz adminga yuborildi. Javobni kuting.")
                    send(ADMIN_ID, f"📢 Yangi reklama murojaati!\nID: {chat_id}\nKimdan: {name} ({uname})\n\nXabar:\n{text}")
    except Exception as e:
        print("Xato:", e)
        time.sleep(3)
