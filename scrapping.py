import requests
import csv

API_KEY = 'YOUR-API-KEY-HERE'
url = f"https://newsapi.org/v2/everything?q=artificial+intelligence&sortBy=publishedAt&apiKey={API_KEY}"

response = requests.get(url)
data = response.json()

articles = data.get('articles', [])

# Save to CSV File

with open('berita-ai.csv', mode='w', newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=['Title', 'Source', 'Datetime', 'URL'])
    writer.writeheader()

    for article in articles:
        
        writer.writerow({
            'Title': article.get('title'),
            'Source': article.get('source', {}).get('name'),
            'Datetime': article.get('publishedAt'),
            'URL': article.get('url')
        })
print(f"✅ {len(articles)} news saved to berita-ai.csv")