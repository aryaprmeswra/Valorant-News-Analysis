import pandas as pd
from collections import Counter

#load data
df = pd.read_csv('data/live_market_news.csv', encoding='utf-8-sig')

#proses keyword
semua_judul = " ".join(df['title'].tolist()).lower()
kata_kata = semua_judul.split()
ignore = ['the', 'a', 'and', 'in', 'of', 'to', 'for', 'is', 'valorant', 'with', 'on', 'at', 'from']
filtered_words = [w for w in kata_kata if w not in ignore and len(w) > 3]

#ambil 10 besar topik
top_topics = Counter(filtered_words).most_common(10)

#mengubah list hasil hitungan menjadi dataframe
df_top = pd.DataFrame(top_topics, columns=['Nama_Topik', 'Jumlah_Muncul'])

#simpan ke file CSV baru khusus untuk grafik
df_top.to_csv('data/report_top_topics.csv', index=False, encoding='utf-8-sig')

print("Berhasil!")