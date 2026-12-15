Main py 













import urllib.request, urllib.parse, json, time, random, os
TOKEN = os.environ.get("BOT_TOKEN")
URL = f"https://api.telegram.org/bot{TOKEN}/"
def get_url(url):
    with urllib.request.urlopen(url) as r: return json.loads(r.read().decode())
def send_msg(chat_id, text):
    data = urllib.parse.urlencode({"chat_id": chat_id, "text": text}).encode()
    urllib.request.urlopen(URL + "sendMessage", data)
print("Nirapod Bot 24h Mode ON")
last_id=0; my_chat_id=None; first_price=None; check_count=0; game_number=None; game_on=False
while True:
    try:
        data=get_url(URL+f"getUpdates?offset={last_id+1}&timeout=5")
        for msg in data.get("result",[]):
            last_id=msg["update_id"]; chat_id=msg["message"]["chat"]["id"]; text=msg["message"].get("text","").lower(); my_chat_id=chat_id
            if text=="/start": send_msg(chat_id,"আসসালামু আলাইকুম! আমি নিরাপদ বট।\n\n/price - বিটকয়েন\n/eth - ইথেরিয়াম\n/safe - টিপস\n/game - খেলা")
            elif text=="/price":
                d=get_url("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"); send_msg(chat_id,f"বিটকয়েন: {d['bitcoin']['usd']} ডলার")
            elif text=="/eth":
                d=get_url("https://api.coingecko.com/api/v3/simple/price?ids=ethereum&vs_currencies=usd"); send_msg(chat_id,f"ইথেরিয়াম: {d['ethereum']['usd']} ডলার")
            elif text=="/safe": send_msg(chat_id,"নিরাপদ থাকার ৩ নিয়ম:\n১. অচেনা লিংকে ক্লিক করবা না\n২. সব টাকা এক জায়গায় লাগাবা না\n৩. পাসওয়ার্ড কাউকে দিবা না")
            elif text=="/game":
                game_number=random.randint(1,10); game_on=True; send_msg(chat_id,"খেলা শুরু! ১ থেকে ১০ এর মধ্যে সংখ্যা ভাবছি। বলো তো কত?")
            elif game_on and text.isdigit():
                guess=int(text)
                if guess==game_number: send_msg(chat_id,f"জিতে গেছো! সংখ্যাটা {game_number} ছিল!"); game_on=False
                elif guess<game_number: send_msg(chat_id,"আরেকটু বড় হবে!")
                else: send_msg(chat_id,"আরেকটু ছোট হবে!")
        check_count+=1
        if my_chat_id is not None and check_count%15==0:
            d=get_url("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"); ekhon=d['bitcoin']['usd']
            if first_price is None: first_price=ekhon
            elif ekhon<first_price*0.98: send_msg(my_chat_id,f"সাবধান! দাম কমতেছে! আগে {first_price}, এখন {ekhon}"); first_price=ekhon
            elif ekhon>first_price*1.02: send_msg(my_chat_id,f"খবর! দাম বাড়তেছে! আগে {first_price}, এখন {ekhon}"); first_price=ekhon
    except Exception as e: print("wait...",e)
    time.sleep(2)