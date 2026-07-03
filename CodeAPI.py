import requests


api_key = "c208d5db96f94f468e1d3134e9ef3187"

url = "https://newsapi.org/v2/everything?q=tesla&from=2026-06-02&sortBy=" \
        "publishedAt&apiKey=c208d5db96f94f468e1d3134e9ef3187"

# Make request
request = requests.get(url)

# Get s dictionary with data
content = request.json()
p
# Access the article titles and description
for article in content["articles"]:
    print(article["title"])
    print(article["description"])

