from pydantic import BaseModel, Field, ValidationError
from typing import Optional
import os
import requests
from dotenv import load_dotenv 

class NewsArticle(BaseModel):
    title: str
    author: Optional[str] = "Unknown"
    description: Optional[str] = None
    url: str
    publishedAt: str

class NewsResponse(BaseModel):
    status: str
    totalResults: int
    articles:list[NewsArticle]

# 1. Load environment variables
load_dotenv()

API_KEY = os.getenv("NEWS_API_KEY")
URL = f"https://newsapi.org/v2/top-headlines?sources=techcrunch&apiKey={API_KEY}"

def fetch_top_news():
    try:
        # 2. Fetch Data (HTTP GET)
        response = requests.get(URL)
        response.raise_for_status()

        data_mentah = response.json()

        # 3. Validasi dengan Pydantic
        # model_validate adalah cara Pydantic mengecek dictionary mentah
        valid_data = NewsResponse.model_validate(data_mentah)
        # 4. Print Hasil yang sudah bersih
        print(f"✅ Berhasil menarik {valid_data.totalResults} berita.\n")
        for art in valid_data.articles[:5]: # Tampilkan 5 berita teratas
            title_len = len(art.title)
            print(f"- {art.title} (By: {art.author})")
            print(f"- {art.title} (By: {art.author})")
            print(f"  [Karakter Judul: {title_len}]")
            print(f"  Publish Date: {art.publishedAt}\n")
    except ValidationError as e:
        print("❌ Struktur data API berubah:", e.json())
    except Exception as e:
        print("❌ Terjadi kesalahan:", e)

if __name__ == "__main__":
    fetch_top_news()