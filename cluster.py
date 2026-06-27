from db import get_connection
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import DBSCAN
import numpy as np

conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
SELECT id,title,summary
FROM articles
""")

articles = cursor.fetchall()

if len(articles) == 0:
    print("No articles found")
    exit()

texts = []

for article in articles:
    texts.append(
        f"{article['title']} {article['summary']}"
    )

vectorizer = TfidfVectorizer(
    stop_words="english",
    max_features=1000
)

X = vectorizer.fit_transform(texts)

clustering = DBSCAN(
    eps=0.8,
    min_samples=2,
    metric="cosine"
)

labels = clustering.fit_predict(X)

cursor.execute("DELETE FROM cluster_articles")
cursor.execute("DELETE FROM clusters")

conn.commit()

unique_clusters = set(labels)

for cluster_id in unique_clusters:

    if cluster_id == -1:
        continue

    indices = np.where(labels == cluster_id)[0]

    words = []

    for idx in indices:
        words.extend(texts[idx].split())

    label = " ".join(words[:3])

    cursor.execute(
        "INSERT INTO clusters(label) VALUES(?)",
        (label,)
    )

    db_cluster_id = cursor.lastrowid

    for idx in indices:

        article_id = articles[idx]["id"]

        cursor.execute("""
        INSERT INTO cluster_articles
        (cluster_id, article_id)
        VALUES (?,?)
        """, (
            db_cluster_id,
            article_id
        ))

conn.commit()
conn.close()

print("Clustering Completed")