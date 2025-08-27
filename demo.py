#!/usr/bin/env python3
"""Demo script for Review Sage Scraper Agent."""

from src.scraper_agent import scrape_with_workflow
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))


def demo_scraping():
    """Demo the scraping functionality."""
    print("🎬 Review Sage - Demo Scraping")
    print("=" * 40)

    # Test with a simple search
    search_term = "action"
    max_movies = 3  # Small number for demo

    print(f"🔍 Searching for: '{search_term}' movies")
    print(f"📽️ Max movies per platform: {max_movies}")
    print()

    try:
        # Run scraping
        result = scrape_with_workflow(search_term, max_movies)

        if result and result.get('total_movies', 0) > 0:
            print(f"\n✅ Demo completed successfully!")
            print(f"📊 Found {result['total_movies']} movies")
            print(f"🌐 Platforms: {', '.join(result.get('platforms', []))}")

            # Show first few results
            print(f"\n📽️ Sample movies:")
            for i, movie in enumerate(result['movies'][:3], 1):
                print(f"{i}. {movie['title']}")
                if movie.get('year'):
                    print(f"   Year: {movie['year']}")
                if movie.get('rating'):
                    print(f"   Rating: {movie['rating']}/10")
                if movie.get('platform'):
                    print(f"   Platform: {movie['platform']}")
                print()
        else:
            print("❌ No movies found in demo!")

    except Exception as e:
        print(f"❌ Demo failed: {e}")


if __name__ == "__main__":
    demo_scraping()
