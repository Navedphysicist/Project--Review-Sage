"""Simple data models for Review Sage."""

from dataclasses import dataclass
from typing import List, Optional, Dict, Any
from datetime import datetime


@dataclass
class Movie:
    """Simple movie data model."""
    title: str
    year: Optional[int] = None
    rating: Optional[float] = None
    genre: Optional[str] = None
    platform: str = ""
    platform_id: str = ""
    url: str = ""
    description: str = ""
    director: str = ""
    cast: List[str] = None
    reviews: List[str] = None
    created_at: str = ""

    def __post_init__(self):
        if self.cast is None:
            self.cast = []
        if self.reviews is None:
            self.reviews = []
        if not self.created_at:
            self.created_at = datetime.now().isoformat()

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "title": self.title,
            "year": self.year,
            "rating": self.rating,
            "genre": self.genre,
            "platform": self.platform,
            "platform_id": self.platform_id,
            "url": self.url,
            "description": self.description,
            "director": self.director,
            "cast": self.cast,
            "reviews": self.reviews,
            "created_at": self.created_at
        }


@dataclass
class ScrapingResult:
    """Result of scraping operation."""
    platform: str
    success: bool
    movies: List[Movie]
    total_movies: int
    error_message: Optional[str] = None
    processing_time: float = 0.0

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "platform": self.platform,
            "success": self.success,
            "total_movies": self.total_movies,
            "error_message": self.error_message,
            "processing_time": self.processing_time,
            "movies": [movie.to_dict() for movie in self.movies]
        }


@dataclass
class ScrapingState:
    """State for scraping workflow."""
    platform: str = ""
    current_page: int = 1
    total_movies: int = 0
    movies: List[Movie] = None
    status: str = "pending"
    error: Optional[str] = None

    def __post_init__(self):
        if self.movies is None:
            self.movies = []

    def add_movie(self, movie: Movie):
        """Add a movie to the state."""
        self.movies.append(movie)
        self.total_movies = len(self.movies)

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "platform": self.platform,
            "current_page": self.current_page,
            "total_movies": self.total_movies,
            "status": self.status,
            "error": self.error
        }
