#!/usr/bin/env python3
"""
01_first_scraper.py — your very first scraper.

Grabs the title of any web page plus every link on it, and prints
them out. Dead simple, but honestly this is the skeleton of almost
every scraper you'll ever write.

Run it:
    python 01_first_scraper.py https://example.com
"""

import sys

import requests
from bs4 import BeautifulSoup

# Pretend to be a normal browser. Some sites block the default
# "python-requests" user agent, this one usually gets through.
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; StarterKitBot/1.0)"}


def scrape(url: str) -> None:
    response = requests.get(url, headers=HEADERS, timeout=15)
    response.raise_for_status()  # blow up loudly if the page 404s etc.

    soup = BeautifulSoup(response.text, "lxml")

    # Page title — fall back to "(no title)" for sloppy pages.
    title = soup.title.string.strip() if soup.title and soup.title.string else "(no title)"
    print(f"Title: {title}\n")

    print("Links found:")
    for link in soup.find_all("a", href=True):
        text = link.get_text(strip=True) or "(no text)"
        print(f"  {text} -> {link['href']}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python 01_first_scraper.py <url>")
        sys.exit(1)
    scrape(sys.argv[1])
