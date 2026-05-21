from flask import Flask, render_template
import json, feedparser, os

app = Flask(__name__)

def fetch_trends():
    feed = feedparser.parse("https://rss.cnn.com/rss/edition.rss")
    entries = feed.entries[:5]
    trends = [{"title": e.title, "link": e.link} for e in entries]
    with open("trends.json", "w") as f:
        json.dump(trends, f)

@app.route("/")
def index():
    with open("trends.json", "r") as f:
        trends = json.load(f)
    return render_template("index.html", trends=trends)

if __name__ == "__main__":
    fetch_trends()
    app.run(host="0.0.0.0", port=5000)