# 🎬 Review Sage - Simple but Complete Version

## Overview
A **complete movie review system** that scrapes, processes, and answers questions about movies. All features included but kept simple and beginner-friendly.

## What It Does
- **Scrapes** movie data from IMDB/BookMyShow
- **Cleans** and removes duplicates
- **Creates embeddings** for smart search
- **Answers questions** like "What's the rating for Jawan?"
- **Schedules** regular scraping

## Simple Architecture (5 Core Parts)

### 1. 🕷️ **Scraper Agent** (Web Scraping)
- Scrapes movie data from websites
- Uses simple requests and BeautifulSoup
- **Max: 100 lines of code**

### 2. 🧹 **Cleaner Agent** (Data Processing)
- Removes duplicates and cleans data
- Simple data validation
- **Max: 80 lines of code**

### 3. 🧠 **Embedding Agent** (AI Processing)
- Creates vector embeddings for movies
- Uses Gemini for smart processing
- **Max: 100 lines of code**

### 4. 📚 **Storage Agent** (Data Management)
- Stores movies and embeddings
- Simple JSON + vector storage
- **Max: 80 lines of code**

### 5. 💬 **Query Agent** (Search & Answer)
- Searches movies by similarity
- Answers user questions
- **Max: 100 lines of code**

## Tech Stack (Simple but Complete)
- **Python 3.11+**
- **Google Gemini** (for AI responses)
- **LangChain** (for agent framework)
- **BeautifulSoup** (for web scraping)
- **ChromaDB** (for vector storage)
- **JSON files** (for movie data)

## User Flow
1. **Scraper** collects movie data automatically
2. **Cleaner** removes duplicates and validates
3. **Embedding** creates AI vectors for search
4. **Storage** saves everything
5. **Query** answers user questions

## Core Features (All Included)
- ✅ **Web scraping** from IMDB/BookMyShow
- ✅ **Data cleaning** and deduplication
- ✅ **Vector embeddings** for smart search
- ✅ **Semantic similarity** search
- ✅ **Scheduled scraping** (daily/weekly)
- ✅ **Question answering** with AI
- ✅ **Movie recommendations**

## Goals
- **Beginner-friendly** code
- **No more than 150 lines** per file
- **Simple functions**, minimal classes
- **Easy to understand** and modify
- **Complete functionality** in simple code
- **Working system** in 1 hour

## What Makes It Simple
- **Single file per agent** (no complex imports)
- **Basic functions** (no advanced patterns)
- **Clear naming** (easy to follow)
- **Minimal dependencies** (only essential packages)
- **Step-by-step** execution (no complex workflows)

## File Structure
```
review-sage/
├── src/
│   ├── scraper_agent.py      # Web scraping
│   ├── cleaner_agent.py      # Data cleaning
│   ├── embedding_agent.py    # AI embeddings
│   ├── storage_agent.py      # Data storage
│   └── query_agent.py        # Search & answers
├── data/
│   ├── movies.json           # Movie data
│   └── embeddings/           # Vector storage
├── main.py                   # Main program
├── requirements.txt           # Dependencies
└── project_read_simple.md    # This file
```

## Next Steps
1. Create simple scraper agent
2. Build data cleaner
3. Add embedding creation
4. Set up storage system
5. Create query interface
6. Connect everything together
