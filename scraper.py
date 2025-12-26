
import argparse
import json
import os
from datetime import datetime
from scrapers.g2 import scrape_g2
from scrapers.capterra import scrape_capterra

def parse_args():
    parser = argparse.ArgumentParser(description="Review Scraper for G2 & Capterra")
    parser.add_argument("--company", required=True, help="Company slug (e.g. chargebee)")
    parser.add_argument("--source", required=True, choices=["g2", "capterra"])
    parser.add_argument("--start_date", required=True, help="YYYY-MM-DD")
    parser.add_argument("--end_date", required=True, help="YYYY-MM-DD")
    return parser.parse_args()

def main():
    args = parse_args()

    start_date = datetime.strptime(args.start_date, "%Y-%m-%d")
    end_date = datetime.strptime(args.end_date, "%Y-%m-%d")

    if start_date > end_date:
        raise ValueError("Start date must be before end date")

    os.makedirs("output", exist_ok=True)

    if args.source == "g2":
        reviews = scrape_g2(args.company, start_date, end_date)
    else:
        reviews = scrape_capterra(args.company, start_date, end_date)

    output_file = f"output/{args.company}_{args.source}_reviews.json"
    with open(output_file, "w") as f:
        json.dump(reviews, f, indent=2)

    print(f"Successfully collected {len(reviews)} reviews from {args.source.upper()}")
    print(f"Output saved to {output_file}")

if __name__ == "__main__":
    main()
