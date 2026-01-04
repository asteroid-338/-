import os
from fastapi import FastAPI
import feedparser
import google.generativeai as genai
from dotenv import load_dotenv
from fastapi.staticfiles import StaticFiles

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-1.5-flash')

app = FastAPI()

# STEP2: カテゴリに沿ったRSS選定
RSS_SOURCES = {
    "tech": "https://wired.jp/rss/",
    "business": "https://www.newsweekjapan.jp/rss/newsweek_all.xml",
    "science": "https://sorae.info/feed"
}

@app.get("/api/news/{category}")
async def get_tagged_news(category: str):
    url = RSS_SOURCES.get(category)
    # ニュース一覧取得
    feed = feedparser.parse(url)
    
    news_list = []
    # 最低10件以上表示
    for entry in feed.entries[:10]:
        # Gemini APIによるタグ付けデータ取得
        prompt = f"以下のニュースタイトルに合う、短い一言のタグを1つだけ生成してください。例:「宇宙」「AI」「投資」\nタイトル：{entry.title}"
        try:
            response = model.generate_content(prompt)
            tag = response.text.strip().replace("#", "")
        except:
            tag = "一般"

        news_list.append({
            "title": entry.title,
            "link": entry.link,
            "tag": tag
        })
    
    return news_list

app.mount("/", StaticFiles(directory="static", html=True), name="static")