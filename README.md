# 🛒 Automated Price Tracker

A Python automation script that monitors e-commerce websites for price drops. Currently configured to run on a scraping sandbox to demonstrate logic without IP bans.

## 📋 Features
* **🕵️‍♂️ Stealth Scraping:** Uses custom User-Agent headers to simulate real browsers.
* **⏰ Automated Scheduling:** Runs continuously in the background at set intervals.
* **📉 Alert Logic:** Triggers alerts when price drops below a specific target.

## 🛠️ Tech Stack
* **Scraping:** BeautifulSoup4 & Requests
* **Scheduling:** Schedule library

## ⚙️ How to Run
1. **Install Dependencies:** `pip install requests beautifulsoup4 schedule`
2. **Run Script:** `python tracker.py`
