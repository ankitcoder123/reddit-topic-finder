import praw

REDDIT_CLIENT_ID = "YOUR_CLIENT_ID"
REDDIT_CLIENT_SECRET = "YOUR_CLIENT_SECRET"
REDDIT_USERNAME = "YOUR_REDDIT_USERNAME"
REDDIT_PASSWORD = "YOUR_REDDIT_PASSWORD"
USER_AGENT = "topic-finder-bot by u/YOUR_REDDIT_USERNAME v1.0"

SUBREDDITS = ["technology", "science", "news", "MachineLearning"]


def create_reddit_client():
    reddit = praw.Reddit(
        client_id=REDDIT_CLIENT_ID,
        client_secret=REDDIT_CLIENT_SECRET,
        username=REDDIT_USERNAME,
        password=REDDIT_PASSWORD,
        user_agent=USER_AGENT,
    )
    reddit.read_only = True
    return reddit


def fetch_hot_posts(reddit, subreddit_name, limit=5):
    subreddit = reddit.subreddit(subreddit_name)
    posts = []
    for submission in subreddit.hot(limit=limit):
        posts.append(
            {
                "subreddit": subreddit_name,
                "title": submission.title,
                "score": submission.score,
                "url": submission.url,
                "permalink": f"https://www.reddit.com{submission.permalink}",
            }
        )
    return posts


def main():
    reddit = create_reddit_client()
    for name in SUBREDDITS:
        print(f"\n=== Hot posts from r/{name} ===")
        posts = fetch_hot_posts(reddit, name, limit=5)
        for p in posts:
            print(f"- {p['title']} (score: {p['score']})")
            print(f"  Link: {p['permalink']}")


if __name__ == "__main__":
    main()
