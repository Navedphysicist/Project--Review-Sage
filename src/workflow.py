"""Simple LangGraph workflow for Review Sage Scraper."""

from typing import Dict, Any, List
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.types import Command

from .scraper_agent import scrape_imdb_movies, scrape_bookmyshow_movies


def create_scraping_workflow():
    """Create the scraping workflow."""
    
    # Define the state
    class ScrapingWorkflowState:
        """State for the scraping workflow."""
        
        def __init__(self):
            self.platforms = ["imdb", "bookmyshow"]
            self.current_platform = 0
            self.movies = []
            self.status = "starting"
            self.error = None
            self.search_term = ""
            self.max_movies = 20
    
    # Define nodes
    def start_node(state: ScrapingWorkflowState) -> Dict[str, Any]:
        """Start the workflow."""
        print(
            f"🚀 Starting scraping workflow for: {state.search_term or 'all movies'}")
        state.status = "scraping"
        return {"status": "scraping", "platforms": state.platforms}
    
    def scrape_platform_node(state: ScrapingWorkflowState) -> Dict[str, Any]:
        """Scrape a specific platform."""
        if state.current_platform >= len(state.platforms):
            return {"status": "completed"}
        
        platform = state.platforms[state.current_platform]
        print(f"🕷️ Scraping {platform}...")
        
        try:
            if platform == "imdb":
                result = scrape_imdb_movies(
                    state.search_term, state.max_movies)
            elif platform == "bookmyshow":
                result = scrape_bookmyshow_movies(
                    state.search_term, state.max_movies)
            else:
                print(f"❌ Unknown platform: {platform}")
                state.current_platform += 1
                return {"status": "scraping"}
            
            if result.success:
                print(f"✅ Found {len(result.movies)} movies from {platform}")
                state.movies.extend(result.movies)
            else:
                print(f"❌ Failed to scrape {platform}: {result.error_message}")
            
        except Exception as e:
            print(f"❌ Error scraping {platform}: {e}")
            state.error = str(e)
        
        state.current_platform += 1
        return {"status": "scraping"}
    
    def complete_node(state: ScrapingWorkflowState) -> Dict[str, Any]:
        """Complete the workflow."""
        state.status = "completed"
        print(f"🎉 Workflow completed! Total movies: {len(state.movies)}")
        
        return {
            "status": "completed",
            "total_movies": len(state.movies),
            "platforms": state.platforms,
            "movies": [movie.to_dict() for movie in state.movies]
        }
    
    # Create the graph
    workflow = StateGraph(ScrapingWorkflowState)
    
    # Add nodes
    workflow.add_node("start", start_node)
    workflow.add_node("scrape_platform", scrape_platform_node)
    workflow.add_node("complete", complete_node)
    
    # Add edges
    workflow.add_edge(START, "start")
    workflow.add_edge("start", "scrape_platform")
    workflow.add_edge("scrape_platform", "scrape_platform")
    workflow.add_edge("scrape_platform", "complete")
    workflow.add_edge("complete", END)
    
    # Compile the workflow
    return workflow.compile()


def run_scraping_workflow(search_term: str = "", max_movies: int = 20) -> Dict[str, Any]:
    """Run the complete scraping workflow."""
    
    # Create workflow
    workflow = create_scraping_workflow()
    
    # Create initial state
    initial_state = ScrapingWorkflowState()
    initial_state.search_term = search_term
    initial_state.max_movies = max_movies
    
    # Run workflow
    print("🚀 Starting LangGraph scraping workflow...")
    result = workflow.invoke(initial_state)
    
    return result


def simple_scraping_workflow(search_term: str = "", max_movies: int = 20) -> Dict[str, Any]:
    """Simple workflow without LangGraph (fallback)."""
    print("🔄 Using simple workflow (LangGraph not available)...")
    
    from .scraper_agent import scrape_with_workflow
    return scrape_with_workflow(search_term, max_movies)
