# 🎬 Review Sage - Scraper Agent

A **simple but complete movie scraping system** that collects movie data from IMDB and BookMyShow using modern AI workflows.

## 🚀 Features

- **🕷️ Web Scraping** from IMDB and BookMyShow
- **🧠 LangGraph Workflows** for intelligent processing
- **📊 Data Storage** in JSON format
- **🔍 Search & Filter** movies by title
- **📈 Detailed Information** including ratings, genres, cast
- **⚡ Simple & Fast** - each file under 150 lines

## 🛠️ Installation

### Prerequisites
- Python 3.11+
- Google API key for Gemini

### Setup
1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set environment variables:**
   ```bash
   cp env_example.txt .env
   # Edit .env with your GOOGLE_API_KEY
   ```

3. **Run the scraper:**
   ```bash
   python main.py
   ```

## 📁 Project Structure

```
review-sage/
├── src/
│   ├── config.py              # Configuration (40 lines)
│   ├── models.py              # Data models (80 lines)
│   ├── scraper_agent.py       # Scraping logic (150 lines)
│   ├── workflow.py            # LangGraph workflow (120 lines)
│   └── __init__.py            # Package init
├── data/                      # Scraped data storage
├── embeddings/                # Vector embeddings (future)
├── main.py                    # Main program (120 lines)
├── requirements.txt            # Dependencies
└── README.md                  # This file
```

## 🧠 How It Works

1. **Scraper Agent** - Collects movie data from websites
2. **LangGraph Workflow** - Orchestrates the scraping process
3. **Data Models** - Simple, clean data structures
4. **Storage** - Saves results to JSON files
5. **Main Program** - User interface and workflow execution

## 🔧 Usage

### Basic Scraping
```bash
python main.py
# Follow prompts to scrape movies
```

### Programmatic Usage
```python
from src.scraper_agent import scrape_with_workflow

# Scrape movies
result = scrape_with_workflow("action", 10)
print(f"Found {result['total_movies']} movies")
```

### LangGraph Workflow
```python
from src.workflow import run_scraping_workflow

# Use advanced workflow
result = run_scraping_workflow("comedy", 15)
```

## 📊 Output Format

```json
{
  "search_term": "action",
  "total_movies": 25,
  "successful_platforms": 2,
  "platforms": ["imdb", "bookmyshow"],
  "movies": [
    {
      "title": "Jawan",
      "year": 2023,
      "rating": 7.2,
      "genre": "Action, Thriller",
      "platform": "imdb",
      "description": "A father who is an ex-cop...",
      "director": "Atlee",
      "cast": ["Shah Rukh Khan", "Nayanthara"]
    }
  ]
}
```

## 🎯 Next Steps

This scraper agent is ready for:
1. **Data Cleaning** - Remove duplicates and validate
2. **Embeddings** - Create AI vectors for search
3. **Query System** - Answer movie questions
4. **Scheduling** - Automatic daily scraping

## 🚨 Important Notes

- **Respectful Scraping** - Built-in delays and user agents
- **Error Handling** - Graceful fallbacks for failures
- **Simple Code** - Easy to understand and modify
- **No Complex Dependencies** - Only essential packages

---

**🎉 Ready to scrape movies! Just add your Google API key and run!**
