import requests
from bs4 import BeautifulSoup
import os

TOKEN = os.environ.get("TELEGRAM_TOKEN")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")
URL = "https://tvf.org.tr/icerikler/duyurular"

def send_telegram(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": text}
    requests.post(url, data=data)

def main():
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(URL, headers=headers, timeout=30)
    soup = BeautifulSoup(r.text, "html.parser")

    links = []
    for a in soup.find_all("a", href=True):
        href = a["href"]
        text = a.get_text(strip=True)
        if "/icerik/" in href and text:
            full_link = href if href.startswith("http") else "https://tvf.org.tr" + href
            links.append((text, full_link))

    keywords = ["kademe", "antrenör", "uygulama eğitim", "antrenor"]
    new_ones = []
    for title, link in links:
        title_lower = title.lower()
        if any(k in title_lower for k in keywords):
            new_ones.append(f"{title}\n{link}")

    if new_ones:
        message = "🏐 Yeni TVF Antrenör Duyurusu!\n\n" + "\n\n".join(new_ones[:5])
        send_telegram(message)
    else:
        print("Yeni ilgili duyuru yok")

if __name__ == "__main__":
    main()
