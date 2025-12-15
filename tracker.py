import requests
from bs4 import BeautifulSoup
import schedule
import time
import smtplib

URL = "http://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html"
TARGET_PRICE = 60.00

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}


def check_price():
    print("🔎 Checking price...")

    try:
        page = requests.get(URL, headers=HEADERS)
        soup = BeautifulSoup(page.content, "html.parser")

        title = soup.find("h1").get_text()

        price_text = soup.find("p", class_="price_color").get_text()

        price = float(price_text.replace("£", ""))

        print(f"   found: {title}")
        print(f"   current price: £{price}")

        if price < TARGET_PRICE:
            send_alert(title, price)
        else:
            print("   Price is still too high. Waiting...")

    except Exception as e:
        print(f"Error: {e}")


def send_alert(product, price):
    print("\n" + "="*30)
    print(f"🚨 PRICE DROP ALERT!")
    print(f"The product '{product}' is now £{price}!")
    print(f"Buy it here: {URL}")
    print("="*30 + "\n")


check_price()

schedule.every(1).minutes.do(check_price)

print("Program is running. Press Ctrl+C to stop.")

while True:
    schedule.run_pending()
    time.sleep(1)
