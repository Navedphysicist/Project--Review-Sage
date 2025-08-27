#!/usr/bin/env python3
"""Main program for Review Sage Scraper Agent."""

from src.workflow import run_scraping_workflow, simple_scraping_workflow
from src.scraper_agent import scrape_with_workflow
import json
import os
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))


def save_movies_to_file(movies_data: dict, filename: str = "data/movies.json"):
    """Save scraped movies to JSON file."""
    try:
        # Create data directory if it doesn't exist
        os.makedirs(os.path.dirname(filename), exist_ok=True)

        # Save to file
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(movies_data, f, indent=2, ensure_ascii=False)

        print(f"💾 Saved {movies_data['total_movies']} movies to {filename}")
        return True

    except Exception as e:
        print(f"❌ Error saving movies: {e}")
        return False


def load_movies_from_file(filename: str = "data/movies.json") -> dict:
    """Load movies from JSON file."""
    try:
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
            print(f"📖 Loaded {data['total_movies']} movies from {filename}")
            return data
        else:
            print(f"📁 No existing data file found: {filename}")
            return {"total_movies": 0, "movies": []}

    except Exception as e:
        print(f"❌ Error loading movies: {e}")
        return {"total_movies": 0, "movies": []}


def show_movie_summary(movies_data: dict):
    """Show a summary of scraped movies."""
    if not movies_data.get('movies'):
        print("❌ No movies found!")
        return

    print(f"\n🎬 Movie Summary ({movies_data['total_movies']} movies):")
    print("=" * 60)

    for i, movie in enumerate(movies_data['movies'][:10], 1):  # Show first 10
        print(f"{i:2d}. {movie['title']}")
        if movie.get('year'):
            print(f"     Year: {movie['year']}")
        if movie.get('rating'):
            print(f"     Rating: {movie['rating']}/10")
        if movie.get('genre'):
            print(f"     Genre: {movie['genre']}")
        if movie.get('platform'):
            print(f"     Platform: {movie['platform']}")
        print()

    if movies_data['total_movies'] > 10:
        print(f"... and {movies_data['total_movies'] - 10} more movies")


def main():
    """Main program."""
    print("🎬 Review Sage - Scraper Agent")
    print("=" * 50)

    # Check if data already exists
    existing_data = load_movies_from_file()

    if existing_data['total_movies'] > 0:
        print(
            f"\n📊 Found existing data: {existing_data['total_movies']} movies")
        show_movie_summary(existing_data)

        choice = input("\n🔄 Do you want to scrape new data? (y/n): ").lower()
        if choice != 'y':
            print("👋 Using existing data. Goodbye!")
            return

    # Get user input
    search_term = input(
        "\n🔍 Enter movie search term (or press Enter for popular movies): ").strip()
    max_movies = input("📽️ Max movies per platform (default 20): ").strip()

    try:
        max_movies = int(max_movies) if max_movies else 20
    except ValueError:
        max_movies = 20

    print(
        f"\n🚀 Starting scraping for: '{search_term or 'popular movies'}' (max {max_movies} per platform)")

    # Try to use LangGraph workflow first
    try:
        print("\n🔄 Attempting to use LangGraph workflow...")
        result = run_scraping_workflow(search_term, max_movies)
    except Exception as e:
        print(f"⚠️ LangGraph workflow failed: {e}")
        print("🔄 Falling back to simple workflow...")
        result = simple_scraping_workflow(search_term, max_movies)

    # Save results
    if result and result.get('total_movies', 0) > 0:
        save_movies_to_file(result)
        show_movie_summary(result)

        print(f"\n✅ Scraping completed successfully!")
        print(f"📊 Total movies: {result['total_movies']}")
        print(f"🌐 Platforms: {', '.join(result.get('platforms', []))}")

    else:
        print("❌ Scraping failed or no movies found!")


if __name__ == "__main__":
    main()
