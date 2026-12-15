import os, threading
from http.server import HTTPServer, BaseHTTPRequestHandler
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.end_headers(); self.wfile.write(b"Bot is running")
    def log_message(self, *a): pass
def keep_alive():
    port = int(os.environ.get("PORT", 10000))
    threading.Thread(target=lambda: HTTPServer(("0.0.0.0", port), H).serve_forever(), daemon=True).start()
keep_alive()
import urllib.request
import urllib.parse
import json
import time
import random
import os

TOKEN = os.environ.get("BOT_TOKEN")
URL = f"https://api.telegram.org/bot{TOKEN}/"

def get_url(url):
    with urllib.request.urlopen(url) as r:
        return json.loads(r.read().decode())

def send_msg(chat_id, text):
    data = urllib.parse.urlencode({"chat_id": chat_id, "text": text}).encode()
    urllib.request.urlopen(URL + "sendMessage", data)

print("Nirapod Bot 24h Mode ON")
last_id = 0
my_chat_id = None
first_price = None
check_count = 0
game_number = None
game_on = False

while True:
    try:
        data = get_url(URL + f"getUpdates?offset={last_id+1}&timeout=5")
        for msg in data.get("result", []):
            last_id = msg["update_id"]
            chat_id = msg["message"]["chat"]["id"]
            text = msg["message"].get("text", "").lower()
            my_chat_id = chat_id
            if text == "/start":
                send_msg(chat_id, "Assalamu Alaikum! Ami Nirapod Bot.\n/price - Bitcoin\n/eth - Ethereum\n/safe - Tips\n/game - Khela")
            elif text == "/price":
                d = get_url("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd")
                send_msg(chat_id, f"Bitcoin: {d['bitcoin']['usd']} Dollar")
            elif text == "/eth":
                d = get_url("https://api.coingecko.com/api/v3/simple/price?ids=ethereum&vs_currencies=usd")
                send_msg(chat_id, f"Ethereum: {d['ethereum']['usd']} Dollar")
            elif text == "/safe":
                send_msg(chat_id, "Nirapod thakar 3 niyom: 1. Ochena link e click korba na 2. Sob taka ek jaigai lagaba na 3. Password kauke diba na")
            elif text == "/game":
                game_number = random.randint(1, 10)
                game_on = True
                send_msg(chat_id, "Khela Shuru! 1 theke 10 er moddhe ekta sonkha vabchi. Bolo to koto?")
            elif game_on and text.isdigit():
                guess = int(text)
                if guess == game_number:
                    send_msg(chat_id, f"Jite gecho! Sonkhata {game_number} chilo!")
                    game_on = False
                elif guess < game_number:
                    send_msg(chat_id, "Arektu boro hobe!")
                else:
                    send_msg(chat_id, "Arektu choto hobe!")
        check_count += 1
        if my_chat_id is not None and check_count % 15 == 0:
            d = get_url("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd")
            ekhon = d['bitcoin']['usd']
            if first_price is None:
                first_price = ekhon
            elif ekhon < first_price * 0.98:
                send_msg(my_chat_id, f"Sabdhan! Dam komtese! Age {first_price}, ekhon {ekhon}")
                first_price = ekhon
            elif ekhon > first_price * 1.02:
                send_msg(my_chat_id, f"Khobor! Dam bartese! Age {first_price}, ekhon {ekhon}")
                first_price = ekhon
    except Exception as e:
        print("wait...", e)
    time.sleep(2)