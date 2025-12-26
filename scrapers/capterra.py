
from bs4 import BeautifulSoup
from datetime import datetime
import time
from utils.http import fetch_page

def scrape_capterra(company, start_date, end_date):
    results = []
    page = 1

    while True:
        url = f"https://www.capterra.com/p/{company.lower()}/reviews?page={page}"
        html = fetch_page(url)
        if not html:
            break

        soup = BeautifulSoup(html, "lxml")
        reviews = soup.select("div.review")
        if not reviews:
            break

        for r in reviews:
            try:
                title = r.select_one("h3").get_text(strip=True)
                review_text = r.select_one("p").get_text(strip=True)
                date_text = r.select_one("span.date").get_text(strip=True)
                review_date = datetime.strptime(date_text, "%b %d, %Y")

                if review_date < start_date:
                    return results

                if start_date <= review_date <= end_date:
                    results.append({
                        "title": title,
                        "review": review_text,
                        "date": review_date.strftime("%Y-%m-%d"),
                        "rating": None,
                        "reviewer": None,
                        "source": "Capterra"
                    })
            except Exception:
                continue

        page += 1
        time.sleep(1)

    return results
