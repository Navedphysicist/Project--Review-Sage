#!/usr/bin/env python3
"""Test script to debug the scraper agent."""

from bs4 import BeautifulSoup
import requests
from src.scraper_agent import scrape_imdb_movies, scrape_bookmyshow_movies
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))


def test_imdb_connection():
    """Test IMDB connection and HTML structure."""
    print("🔍 Testing IMDB connection...")

    try:
        # Test basic connection
        url = "https://www.imdb.com/search/title/?title_type=feature&sort=num_votes,desc"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }

        response = requests.get(url, headers=headers, timeout=30)
        print(f"✅ Status Code: {response.status_code}")
        print(f"✅ Content Length: {len(response.content)} characters")

        # Parse HTML
        soup = BeautifulSoup(response.content, 'html.parser')

        # Look for movie containers
        containers = soup.find_all('div', class_='lister-item mode-advanced')
        print(f"✅ Found {len(containers)} movie containers")

        if containers:
            # Show first container structure
            first = containers[0]
            print(f"✅ First container classes: {first.get('class', [])}")

            # Look for title
            title_elem = first.find('h3', class_='lister-item-header')
            if title_elem:
                title_link = title_elem.find('a')
                if title_link:
                    print(f"✅ Found title: {title_link.text.strip()}")
                else:
                    print("❌ No title link found")
            else:
                print("❌ No title element found")

        else:
            # Try alternative selectors
            print("🔍 Trying alternative selectors...")
            alt_containers = soup.find_all('div', class_='lister-item')
            print(f"Alternative containers: {len(alt_containers)}")

            if alt_containers:
                first = alt_containers[0]
                print(f"First alt container classes: {first.get('class', [])}")

    except Exception as e:
        print(f"❌ Error: {e}")


def test_bookmyshow_connection():
    """Test BookMyShow connection."""
    print("\n🔍 Testing BookMyShow connection...")

    try:
        url = "https://in.bookmyshow.com/movies"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }

        response = requests.get(url, headers=headers, timeout=30)
        print(f"✅ Status Code: {response.status_code}")
        print(f"✅ Content Length: {len(response.content)} characters")

        # Parse HTML
        soup = BeautifulSoup(response.content, 'html.parser')

        # Look for movie containers
        containers = soup.find_all('div', class_='movie-card')
        print(f"✅ Found {len(containers)} movie cards")

        if containers:
            first = containers[0]
            print(f"✅ First container classes: {first.get('class', [])}")

            title_elem = first.find('h3', class_='movie-title')
            if title_elem:
                print(f"✅ Found title: {title_elem.text.strip()}")
            else:
                print("❌ No title element found")
        else:
            print("🔍 Trying alternative selectors...")
            # Look for any movie-related elements
            movie_elements = soup.find_all(
                ['h1', 'h2', 'h3'], string=lambda text: text and 'movie' in text.lower())
            print(f"Movie-related elements: {len(movie_elements)}")

    except Exception as e:
        print(f"❌ Error: {e}")


def test_scraper_functions():
    """Test the actual scraper functions."""
    print("\n🧪 Testing scraper functions...")

    # Test IMDB scraper
    print("\n📽️ Testing IMDB scraper...")
    imdb_result = scrape_imdb_movies("", 2)
    print(f"IMDB Success: {imdb_result.success}")
    print(f"IMDB Movies Found: {len(imdb_result.movies)}")
    if imdb_result.error_message:
        print(f"IMDB Error: {imdb_result.error_message}")

    # Test BookMyShow scraper
    print("\n📽️ Testing BookMyShow scraper...")
    bms_result = scrape_bookmyshow_movies("", 2)
    print(f"BookMyShow Success: {bms_result.success}")
    print(f"BookMyShow Movies Found: {len(bms_result.movies)}")
    if bms_result.error_message:
        print(f"BookMyShow Error: {bms_result.error_message}")


if __name__ == "__main__":
    print("🎬 Review Sage - Scraper Debug Test")
    print("=" * 50)

    test_imdb_connection()
    test_bookmyshow_connection()
    test_scraper_functions()

    print("\n✅ Debug test completed!")
