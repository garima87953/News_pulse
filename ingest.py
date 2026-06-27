import feedparser
import requests
from bs4 import BeautifulSoup
from db import get_connection

RSS_FEEDS = {
    "BBC": "http://feeds.bbci.co.uk/news/rss.xml",
    "NPR": "https://feeds.npr.org/1001/rss.xml",
    "Guardian": "https://www.theguardian.com/world/rss"
}

def extract_article(url):
    try:
        response = requests.get(url, timeout=10)

        soup = BeautifulSoup(response.text, "html.parser")

        paragraphs = soup.find_all("p")

        content = " ".join(
            [p.get_text(strip=True) for p in paragraphs]
        )

        return content[:5000]

    except Exception:
        return ""

def save_article(article):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
        INSERT INTO articles
        (title,link,source,summary,content,published)
        VALUES(?,?,?,?,?,?)
        """, (
            article["title"],
            article["link"],
            article["source"],
            article["summary"],
            article["content"],
            article["published"]
        ))

        conn.commit()

    except Exception:
        pass

    conn.close()

def ingest():
    for source, feed_url in RSS_FEEDS.items():

        print(f"Fetching {source}...")

        feed = feedparser.parse(feed_url)

        for entry in feed.entries:

            title = entry.get("title", "")
            link = entry.get("link", "")
            summary = entry.get("summary", "")
            published = entry.get("published", "")

            content = extract_article(link)

            article = {
                "title": title,
                "link": link,
                "source": source,
                "summary": summary,
                "content": content,
                "published": published
            }

            save_article(article)

    print("RSS Ingestion Completed")

if __name__ == "__main__":
    ingest()