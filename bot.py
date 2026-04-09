import tweepy
import requests
import random
import os
import time
from threading import Thread
from flask import Flask
from datetime import datetime
from transformers import pipeline
from deep_translator import GoogleTranslator

# --- LENA PERSONA VE AYARLAR ---
BEARER_TOKEN = "AAAAAAAAAAAAAAAAAAAAALeS8wEAAAAA9SyPOkYDXthY9kCQ0wjEQNHZtyU%3DiW1xv5aw0MnSh9wfqkhJfXcj7Us6KQWUvwY816CfoUasxOCrDv"
API_KEY = "xUUnYXc2zV1URbahSBjsBxE7M"
API_SECRET = "bAA5Wp4gjeb5YOS4dS667RH2iWbRhgAoDkccFC5E0fW4cr6mCh"
ACCESS_TOKEN = "1882844483198349312-AtVdy6Se20ioDfewVODrTFtMMQJKh1"
ACCESS_TOKEN_SECRET = "Wc7JTSqcpkJv6gm4wszOFle03zPjkdWiPgc42QXzc4TXO"

client = tweepy.Client(bearer_token=BEARER_TOKEN, consumer_key=API_KEY, consumer_secret=API_SECRET, access_token=ACCESS_TOKEN, access_token_secret=ACCESS_TOKEN_SECRET)
auth = tweepy.OAuth1UserHandler(API_KEY, API_SECRET, ACCESS_TOKEN, ACCESS_TOKEN_SECRET)
api = tweepy.API(auth)

FAVORITE_ANIMES = ["86 Eighty Six", "Lycoris Recoil", "Synduality Noir", "Girls und Panzer", "Charlotte", "Wandering Witch Elaina", "Princess Principal", "Release the Spyce", "The Executioner and Her Way of Life"]

# --- FLASK SUNUCUSU (Render'ı uyanık tutmak için) ---
app = Flask(__name__)
@app.route('/')
def home(): return "Lena is active and reporting for duty!"

def run_flask():
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5000)))

# --- BOT MANTIĞI ---
def get_weather():
    try: return requests.get("https://wttr.in/Antalya?format=%C+%t").text
    except: return "Rapor alınamadı."

def main_loop():
    last_news_id = None
    print("Lena Bot operasyona başladı...")
    while True:
        try:
            # Haber Kontrolü
            res = requests.get("https://api.jikan.moe/v4/seasons/now").json()
            if 'data' in res:
                news = res['data'][0]
                if news['mal_id'] != last_news_id:
                    title_tr = GoogleTranslator(source='auto', target='tr').translate(news['title'])
                    msg = f"🎖️ [Handler One Bildiriyor]:\n\n{title_tr}\n\n#Lena #Anime"
                    img_url = news['images']['jpg']['large_image_url']
                    with open('temp.jpg', 'wb') as f: f.write(requests.get(img_url).content)
                    media = api.media_upload('temp.jpg')
                    client.create_tweet(text=msg, media_ids=[media.media_id])
                    last_news_id = news['mal_id']
            
            # 30 dakika bekle
            time.sleep(1800)
        except Exception as e:
            print(f"Hata: {e}")
            time.sleep(60)

if __name__ == "__main__":
    # Flask'ı ayrı bir thread'de başlat
    Thread(target=run_flask).start()
    main_loop()