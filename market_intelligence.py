import requests
import pandas as pd
from datetime import datetime
import os
from dotenv import load_dotenv

os.makedirs('data', exist_ok=True)

load_dotenv()
API_KEY = os.getenv("NEWS_API_KEY")
TOPIC = 'valorant' 

def fetch_market_data():
    print(f"Mengambil berita tentang: {TOPIC}")
    url = f'https://newsapi.org/v2/everything?q={TOPIC}&sortBy=publishedAt&apiKey={API_KEY}'
    
    response = requests.get(url)
    data = response.json()
    
    if data['status'] == 'ok':
        articles = data['articles']
        df = pd.DataFrame(articles)
        
        #ngqambil kolom yang penting aja
        df = df[['publishedAt', 'title', 'source', 'description']]
        
        #membersihkan format tanggal
        df['publishedAt'] = pd.to_datetime(df['publishedAt']).dt.date
        
        return df
    else:
        print("Gagal mengambil data. Cek API Key.")
        return None

df_news = fetch_market_data()

if df_news is not None:
    #save ke CSV pake encoding utf 8
    df_news.to_csv('data/live_market_news.csv', index=False, encoding='utf-8-sig')
    
    print(f"Berhasil mengolah {len(df_news)} berita terbaru!")
    
    print("\nPreview 5 Berita Teratas")
    for index, row in df_news.head(5).iterrows():
        clean_title = row['title'].encode('ascii', 'ignore').decode('ascii')
        # Ekstraksi nama sumber agar tidak error saat print
        source_name = row['source']['name'] if isinstance(row['source'], dict) else row['source']
        print(f"- {clean_title} ({source_name})")

else:
    print("Error")