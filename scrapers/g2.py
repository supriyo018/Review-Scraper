
from bs4 import BeautifulSoup
from datetime import datetime
import time
from utils.http import fetch_page

def scrape_g2(company, start_date, end_date):
    results = []
    page = 1

    while True:
        url = f"https://www.g2.com/products/{company.lower()}/reviews?page={page}"
        html = fetch_page(url)
        if not html:
            break

        soup = BeautifulSoup(html, "lxml")
        reviews = soup.select("div.paper")
        if not reviews:
            break

        for r in reviews:
            try:
                title = r.select_one("h3").get_text(strip=True)
                review_text = r.select_one("p").get_text(strip=True)
                date_text = r.select_one("time")["datetime"][:10]
                review_date = datetime.strptime(date_text, "%Y-%m-%d")

                if review_date < start_date:
                    return results

                if start_date <= review_date <= end_date:
                    results.append({
                        "title": title,
                        "review": review_text,
                        "date": date_text,
                        "rating": None,
                        "reviewer": None,
                        "source": "G2"
                    })
            except Exception:
                continue

        page += 1
        time.sleep(1)

    return results
