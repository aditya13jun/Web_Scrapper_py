# import requests

# response = requests.get("https://quotes.toscrape.com/")

# print(response.text)

import requests
import csv
from bs4 import BeautifulSoup
headers = {"User-Agent": "Mozilla/5.0"}

response = requests.get("https://quotes.toscrape.com/", headers=headers)
print(response.status_code)    #To check status of the website...

soup = BeautifulSoup(response.text, 'html.parser')   #parser: which tool to use to read the code...
quotes = soup.find_all('div', class_='quote')

for quote in quotes:
    text = quote.find('span', class_='text').text
    author = quote.find('small', class_='author').text
    tags = []
    for tag in quote.find_all('a', class_='tag'):
        tags.append(tag.text)
    print(text, '\n-', author)    #\n add blank line between each quote...
    print('Tags:', ', '.join(tags), '\n')    #Join tag joins all tag into one clean string seperatted by comma...

with open('quotes.csv', 'w', newline='', encoding='utf-8') as f:
    writer  = csv.writer(f)
    writer.writerow(['Quote', 'Author', 'tags'])
    for quote in quotes:
        text = quote.find('span', class_='text').text
        author = quote.find('small', class_='author').text
        tags = []
        for tag in quote.find_all('a', class_='tag'):
            tags.append(tag.text)
        writer.writerow([text, author, tags])

print('Done! Csv file is ready.')

# Types of error to encounter:
# 1). NoneType Error : Object ahs no attribute.
# 2). Empty Results : Wrong class name.
# 3). Connection Timeout : Network error or too much loading time. Use 'try & except' to solve it.

# Things to do before scraping a website:
# 1). Always check \robots.txt .
# 2). Maintain delay between requests and be polite.
# 3). Always read 'terms of service' to not start any illegal activity.