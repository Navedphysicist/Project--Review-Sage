"""Simple configuration for Review Sage Scraper Agent."""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Configuration
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")

# Scraping Configuration
SCRAPING_DELAY = int(os.getenv("SCRAPING_DELAY", "2"))
MAX_MOVIES_PER_PLATFORM = int(os.getenv("MAX_MOVIES_PER_PLATFORM", "50"))
USER_AGENT = os.getenv(
    "USER_AGENT", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")

# Data Configuration
DATA_DIR = os.getenv("DATA_DIR", "data")
MOVIES_FILE = os.getenv("MOVIES_FILE", "movies.json")
EMBEDDINGS_DIR = os.getenv("EMBEDDINGS_DIR", "embeddings")

# Platform URLs
PLATFORMS = {
    "imdb": {
        "base_url": "https://www.imdb.com",
        "search_url": "https://www.imdb.com/search/title/",
        "headers": {
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"
        }
    },
    "bookmyshow": {
        "base_url": "https://in.bookmyshow.com",
        "search_url": "https://in.bookmyshow.com/search/",
        "headers": {
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"
        }
    }
}
