import os
import json
import pandas as pd
import random

# -----------------------------------
# READ KEYWORDS
# -----------------------------------

with open("keywords.txt", "r") as file:

    keywords = [line.strip() for line in file.readlines()]

# -----------------------------------
# CREATE VIDEO DIRECTORY
# -----------------------------------

base_video_folder = "videos"

os.makedirs(base_video_folder, exist_ok=True)

all_tweets = []

# -----------------------------------
# GENERATE SAMPLE DATA
# -----------------------------------

for keyword in keywords:

    print(f"\nSearching for: {keyword}")

    category = keyword.split()[0].lower()

    category_folder = os.path.join(
        base_video_folder,
        category
    )

    os.makedirs(category_folder, exist_ok=True)

    # Generate sample posts

    for i in range(10):

        tweet_data = {

            "keyword": keyword,

            "category": category,

            "text": f"Sample tweet about {keyword}",

            "username": f"user_{random.randint(1,100)}",

            "tweet_link": f"https://twitter.com/post/{random.randint(1000,9999)}",

            "media_link": f"https://videos.com/video{i}.mp4",

            "timestamp": "2026-05-20",

            "likes": random.randint(50,5000),

            "reposts": random.randint(10,1000)
        }

        all_tweets.append(tweet_data)

# -----------------------------------
# CREATE DATAFRAME
# -----------------------------------

df = pd.DataFrame(all_tweets)

# -----------------------------------
# REMOVE DUPLICATES
# -----------------------------------

df.drop_duplicates(
    subset=["tweet_link"],
    inplace=True
)

# -----------------------------------
# CREATE OUTPUT DIRECTORY
# -----------------------------------

os.makedirs("outputs", exist_ok=True)

# -----------------------------------
# SAVE CSV
# -----------------------------------

df.to_csv(
    "outputs/merged_tweets.csv",
    index=False
)

# -----------------------------------
# SAVE JSON
# -----------------------------------

with open(
    "outputs/merged_tweets.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        df.to_dict(orient="records"),
        file,
        indent=4
    )

print("\nContext based scraping completed!")

print(df.head())