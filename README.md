# Web Scraping Script with Python

## Description
This repository contains a Python script for web scraping using **Requests** and **BeautifulSoup**. The script extracts all image sources and hyperlinks from a target website and stores them in a **PostgreSQL** database.

---

## Features
- Fetch a website's HTML content using `requests`.
- Extract all `<img>` tags and store their `src` attributes.
- Extract all `<a>` tags and store their `href` attributes.
- Store the scraped data in a PostgreSQL database for easy access.
- Automatically create the database table if it does not exist.

---

## Requirements
- Python 3.x
- `requests`
- `beautifulsoup4`
- `psycopg2`
