import requests
import json
from datetime import datetime, timedelta

API_KEY = 'b19c3ba9335a41a692a5dc7f900aabf7'
FILENAME = 'news_articles.json'

# Use 'q' for complex queries
SEARCH_QUERY = '(Nigeria OR Ghana OR Kenya OR "South Africa") AND (policy OR governance OR economy)'

# Look back 7 days
FROM_DATE = (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')

url = (
    'https://newsapi.org/v2/everything?'
    f'q={SEARCH_QUERY}&'  # use q instead of qInTitle
    f'from={FROM_DATE}&'
    'language=en&'
    'sortBy=relevancy&'
    f'apiKey={API_KEY}'
)

try:
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()

    if data.get("status") != "ok":
        print("API Error:", data)
    else:
        articles = data.get('articles', [])
        print(f"Found {len(articles)} articles from NewsAPI.")

        with open(FILENAME, 'w', encoding='utf-8') as f:
            json.dump(articles, f, ensure_ascii=False, indent=4)

        print(f"Saved {len(articles)} articles to {FILENAME}")

except requests.exceptions.RequestException as e:
    print(f"Could not fetch data. Error: {e}")
    if hasattr(e, 'response') and e.response is not None:
        print("API Response:", e.response.json())
