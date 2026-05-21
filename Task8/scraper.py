import os
import pandas as pd
import json
from utils import make_request, parse_html
from config import SEARCH_KEYWORDS

OUTPUT_DIR = "outputs"

all_tweets = []

for keyword in SEARCH_KEYWORDS:

    print(f"\nSearching for: {keyword}")

    search_url = f"https://nitter.net/search?f=tweets&q={keyword}"

    html = make_request(search_url)

    if html is None:
        continue

    soup = parse_html(html)

    tweets = soup.find_all("div", class_="timeline-item")

    for tweet in tweets:

        try:

            text = tweet.find(
                "div",
                class_="tweet-content"
            ).text.strip()

        except:
            text = "N/A"

        try:

            username = tweet.find(
                "a",
                class_="username"
            ).text.strip()

        except:
            username = "N/A"

        try:

            tweet_link = (
                "https://nitter.net" +
                tweet.find("a", class_="tweet-link")["href"]
            )

        except:
            tweet_link = "N/A"

        try:

            timestamp = tweet.find(
                "span",
                class_="tweet-date"
            ).text.strip()

        except:
            timestamp = "N/A"

        try:

            media = tweet.find("video")

            if media:
                media_link = media["src"]
            else:
                media_link = "No Video"

        except:
            media_link = "N/A"

        try:

            stats = tweet.find_all(
                "span",
                class_="tweet-stat"
            )

            likes = stats[1].text.strip()

            reposts = stats[0].text.strip()

        except:

            likes = "N/A"

            reposts = "N/A"

        tweet_data = {

            "keyword": keyword,
            "text": text,
            "username": username,
            "tweet_link": tweet_link,
            "media_link": media_link,
            "timestamp": timestamp,
            "likes": likes,
            "reposts": reposts
        }

        all_tweets.append(tweet_data)



df = pd.DataFrame(all_tweets)

os.makedirs(OUTPUT_DIR, exist_ok=True)

csv_path = os.path.join(OUTPUT_DIR, "tweets.csv")
json_path = os.path.join(OUTPUT_DIR, "tweets.json")

df.to_csv(
    csv_path,
    index=False
)

with open(
    json_path,
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        all_tweets,
        file,
        indent=4,
        ensure_ascii=False
    )

print("\nScraping completed successfully!")