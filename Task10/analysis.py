import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("outputs", exist_ok=True)

df = pd.read_csv(
    r"C:\Users\ANISH\Desktop\assignments\Task 9\outputs\merged_tweets.csv"
)

df["likes"] = pd.to_numeric(
    df["likes"],
    errors="coerce"
)

df["reposts"] = pd.to_numeric(
    df["reposts"],
    errors="coerce"
)

df.fillna(0, inplace=True)

total_videos = (
    df["media_link"] != "No Video"
).sum()

unique_creators = df["username"].nunique()

keyword_counts = df["keyword"].value_counts()

average_likes = df["likes"].mean()

average_reposts = df["reposts"].mean()

df["total_engagement"] = (
    df["likes"] + df["reposts"]
)

top_posts = df.sort_values(
    by="total_engagement",
    ascending=False
).head(5)

top_posts.to_csv(
    r"C:\Users\ANISH\Desktop\assignments\Task10\top_posts.csv",
    index=False
)

plt.figure(figsize=(10, 6))

keyword_counts.plot(kind="bar")

plt.title("Most Common Keywords")

plt.xlabel("Keywords")

plt.ylabel("Count")

plt.grid(
    True,
    linestyle='--',
    alpha=0.6
)

plt.xticks(rotation=15)

plt.tight_layout()

plt.savefig(
    r"C:\Users\ANISH\Desktop\assignments\Task10\keyword_bar_chart.png",
    dpi=300
)

plt.close()

plt.figure(figsize=(10, 6))

plt.hist(
    df["total_engagement"],
    bins=10,
    edgecolor='black',
    alpha=0.8
)

plt.title("Engagement Distribution")

plt.xlabel("Total Engagement")

plt.ylabel("Frequency")

plt.grid(
    True,
    linestyle='--',
    alpha=0.6
)

plt.tight_layout()

plt.savefig(
    r"C:\Users\ANISH\Desktop\assignments\Task10\engagement_histogram.png",
    dpi=300
)

plt.close()

report = f"""
========================================
SOCIAL MEDIA DATA SUMMARY REPORT
========================================

----------------------------------------
TOTAL VIDEOS COLLECTED
----------------------------------------
{total_videos}

----------------------------------------
TOTAL UNIQUE CREATORS
----------------------------------------
{unique_creators}

----------------------------------------
MOST COMMON KEYWORDS
----------------------------------------
{keyword_counts.to_string()}

----------------------------------------
AVERAGE ENGAGEMENT STATISTICS
----------------------------------------
Average Likes: {average_likes:.2f}

Average Reposts: {average_reposts:.2f}

----------------------------------------
TOP PERFORMING POSTS
----------------------------------------
{top_posts[['username','text','total_engagement']].to_string(index=False)}

----------------------------------------
KEY OBSERVATIONS
----------------------------------------

1. Some keywords generated more content
   than others.

2. A few creators produced higher
   engagement compared to others.

3. Engagement distribution varies
   significantly among posts.

4. Duplicate data and missing values
   were cleaned during preprocessing.

5. Visualizations helped identify
   keyword popularity and engagement
   trends effectively.

========================================
END OF REPORT
========================================
"""

with open(
    r"C:\Users\ANISH\Desktop\assignments\Task10\summary_report.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write(report)

print("\nTask 10 analysis completed successfully!")

print("\nSUMMARY REPORT:\n")

print(report)

print("\nGenerated Files:")

print(
    "\n1. outputs/keyword_bar_chart.png"
)

print(
    "2. outputs/engagement_histogram.png"
)

print(
    "3. outputs/top_posts.csv"
)

print(
    "4. outputs/summary_report.txt"
)