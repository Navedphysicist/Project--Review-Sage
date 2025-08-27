"""Simple Scraper Agent for Review Sage."""

import time
import requests
from typing import List, Dict, Any
from .config import SCRAPING_DELAY
from .models import Movie, ScrapingResult


def get_mock_movies(search_term: str = "", max_movies: int = 20) -> ScrapingResult:
    """Get mock movie data for testing."""
    start_time = time.time()
    movies = []
    
    # Sample movie data
    sample_movies = [
        {
            "title": "Jawan",
            "year": 2023,
            "rating": 4.2,
            "genre": "Action, Thriller",
            "platform": "mock",
            "description": "A father who is an ex-cop and his son who is a cop, both fight against corruption and injustice."
        },
        {
            "title": "Pathaan",
            "year": 2023,
            "rating": 4.0,
            "genre": "Action, Thriller",
            "platform": "mock",
            "description": "An Indian spy battles against the leader of a gang of mercenaries who have a nefarious plan to target India."
        },
        {
            "title": "Animal",
            "year": 2023,
            "rating": 3.8,
            "genre": "Action, Crime, Drama",
            "platform": "mock",
            "description": "A father, who is often away due to work, is unable to comprehend the intensity of his son's love."
        },
        {
            "title": "Dunki",
            "year": 2023,
            "rating": 3.5,
            "genre": "Comedy, Drama",
            "platform": "mock",
            "description": "Four friends from a village in Punjab share a common dream: to go to England."
        },
        {
            "title": "12th Fail",
            "year": 2023,
            "rating": 4.5,
            "genre": "Biography, Drama",
            "platform": "mock",
            "description": "Based on a true story, a UPSC aspirant's journey from a small village to becoming an IPS officer."
        }
    ]
    
    # Filter by search term if provided
    if search_term:
        filtered_movies = [m for m in sample_movies if search_term.lower() in m["title"].lower() or search_term.lower() in m["genre"].lower()]
    else:
        filtered_movies = sample_movies
    
    # Limit to max_movies
    filtered_movies = filtered_movies[:max_movies]
    
    for movie_data in filtered_movies:
        movie = Movie(
            title=movie_data["title"],
            year=movie_data["year"],
            rating=movie_data["rating"],
            genre=movie_data["genre"],
            platform=movie_data["platform"],
            platform_id=movie_data["title"].lower().replace(' ', '-'),
            url=f"https://example.com/movie/{movie_data['title'].lower().replace(' ', '-')}",
            description=movie_data["description"],
            created_at=time.strftime('%Y-%m-%d %H:%M:%S')
        )
        movies.append(movie)
        print(f"  ✅ Added: {movie.title} ({movie.year}) - Rating: {movie.rating}/5")
    
    time.sleep(SCRAPING_DELAY)
    return ScrapingResult(
        platform="mock",
        success=True,
        movies=movies,
        total_movies=len(movies),
        processing_time=time.time() - start_time
    )


def scrape_movie_api(search_term: str = "", max_movies: int = 20) -> ScrapingResult:
    """Scrape movies from a public movie API."""
    start_time = time.time()
    movies = []
    
    try:
        # Use a public movie API that actually works
        if search_term:
            api_url = f"https://api.themoviedb.org/3/search/movie?query={search_term}&api_key=1b5adf76a72a13bad99b8fc0c68cb085&language=en-US&page=1"
        else:
            api_url = "https://api.themoviedb.org/3/movie/popular?api_key=1b5adf76a72a13bad99b8fc0c68cb085&language=en-US&page=1"
        
        response = requests.get(api_url, timeout=30)
        response.raise_for_status()
        
        data = response.json()
        movie_list = data.get('results', [])
        
        print(f"🔍 Found {len(movie_list)} movies from API")
        
        for movie_data in movie_list[:max_movies]:
            try:
                title = movie_data.get('title', 'Unknown Title')
                year = movie_data.get('release_date', '')[:4] if movie_data.get('release_date') else None
                rating = movie_data.get('vote_average', 0) / 2  # Convert 10-scale to 5-scale
                genre_ids = movie_data.get('genre_ids', [])
                
                # Get genre names
                genre_names = []
                if genre_ids:
                    genre_response = requests.get(f"https://api.themoviedb.org/3/genre/movie/list?api_key=1b5adf76a72a13bad99b8fc0c68cb085&language=en-US")
                    if genre_response.status_code == 200:
                        genre_data = genre_response.json()
                        genre_map = {g['id']: g['name'] for g in genre_data.get('genres', [])}
                        genre_names = [genre_map.get(gid, '') for gid in genre_ids[:3]]
                
                # Create movie object
                movie = Movie(
                    title=title,
                    year=int(year) if year and year.isdigit() else None,
                    rating=rating if rating > 0 else None,
                    genre=', '.join(genre_names) if genre_names else None,
                    platform="themoviedb",
                    platform_id=str(movie_data.get('id', '')),
                    url=f"https://www.themoviedb.org/movie/{movie_data.get('id', '')}",
                    description=movie_data.get('overview', '')[:200] + '...' if movie_data.get('overview') else '',
                    created_at=time.strftime('%Y-%m-%d %H:%M:%S')
                )
                
                movies.append(movie)
                print(f"  ✅ Added: {title} ({year or 'N/A'}) - Rating: {rating:.1f}/5")
                
            except Exception as e:
                print(f"  ❌ Error parsing movie: {e}")
                continue
        
        time.sleep(SCRAPING_DELAY)
        return ScrapingResult(
            platform="themoviedb",
            success=True,
            movies=movies,
            total_movies=len(movies),
            processing_time=time.time() - start_time
        )
        
    except Exception as e:
        print(f"⚠️ API failed: {e}")
        print("🔄 Falling back to mock data...")
        return get_mock_movies(search_term, max_movies)


def scrape_imdb_movies(search_term: str = "", max_movies: int = 20) -> ScrapingResult:
    """Scrape movies from IMDB (fallback to API)."""
    print("⚠️ IMDB scraping disabled due to anti-bot protection")
    print("🔄 Falling back to Movie API...")
    return scrape_movie_api(search_term, max_movies)


def scrape_bookmyshow_movies(search_term: str = "", max_movies: int = 20) -> ScrapingResult:
    """Scrape movies from BookMyShow (fallback to API)."""
    print("⚠️ BookMyShow scraping disabled due to anti-bot protection")
    print("🔄 Falling back to Movie API...")
    return scrape_movie_api(search_term, max_movies)


def scrape_with_workflow(search_term: str = "", max_movies: int = 20) -> Dict[str, Any]:
    """Main scraping workflow."""
    print("🚀 Starting scraping workflow...")
    
    print("🕷️ Scraping from Movie API...")
    api_result = scrape_movie_api(search_term, max_movies)
    
    all_movies = []
    if api_result.success:
        all_movies.extend(api_result.movies)
    
    total_movies = len(all_movies)
    successful_platforms = 1 if api_result.success else 0
    
    workflow_result = {
        "search_term": search_term,
        "total_movies": total_movies,
        "successful_platforms": successful_platforms,
        "platforms": [api_result.platform] if api_result.success else [],
        "movies": [movie.to_dict() for movie in all_movies],
        "status": "completed"
    }
    
    print(f"✅ Scraping workflow completed! Found {total_movies} movies from {successful_platforms} platform(s).")
    return workflow_result
