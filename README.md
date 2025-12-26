
# Review Scraper – G2 & Capterra

## Overview
This project scrapes public product reviews from G2 and Capterra within a given
date range and outputs structured JSON data.

## Architecture
- scraper.py: CLI entry point
- scrapers/: Source-specific scraping logic
- utils/: Shared helpers

## Usage
python scraper.py --company chargebee --source g2 --start_date 2024-01-01 --end_date 2024-06-30

## Assumptions
- The company name provided should match the public URL slug used by the review platform
  (e.g., chargebee → https://www.g2.com/products/chargebee)
- Reviews are publicly accessible without authentication

## Limitations
- Depends on current HTML structure
- JavaScript-rendered content is not handled
