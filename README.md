# 🌐 Python Web Scraper

A simple Python web scraper that extracts quotes, authors, and tags from **https://quotes.toscrape.com/** using **Requests** and **BeautifulSoup**, then saves the data into a CSV file.

## 🚀 Features

- Scrapes quotes from the website
- Extracts quote text, author, and tags
- Displays the data in the terminal
- Saves the scraped data to `quotes.csv`

## 🛠️ Technologies Used

- Python
- Requests
- BeautifulSoup4
- CSV

## 📦 Installation

Install the required libraries:

```bash
pip install requests beautifulsoup4
```

## ▶️ Run the Project

```bash
python web_scraper.py
```

## 📁 Output

The script generates a file named **`quotes.csv`** with the following columns:

| Quote | Author | Tags |
|--------|---------|------|

## ⚠️ Notes

- Uses a custom User-Agent for sending requests.
- Always check a website's `robots.txt` and Terms of Service before scraping.
- Consider using `try-except` blocks to handle network errors gracefully.

## 👨‍💻 Author

**Aditya Harsh**
