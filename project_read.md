## 1. Product Overview → Review Sage

**Review Sage** is an intelligent, agentic retrieval-augmented platform that collects, indexes, and enables natural language access to movie ratings and reviews scraped from sites like IMDB and BookMyShow. The system uses agents for web scraping, data cleaning, indexing, and retrieval, empowering users to ask questions like “What’s the rating for Jawan?” or “List movies with reviews above 4 stars,” and receive instant, contextual responses powered by AI.

---

## 2. Target Users

- Movie enthusiasts and cinephiles
- Students and teams exploring AI/RAG workflows
- Bloggers or content creators looking for quick review insights
- Anyone deciding what movie to watch based on up-to-date reviews

---

## 3. Problem Statement

Everyday users struggle with:

- Manually searching multiple platforms (IMDB, BookMyShow) for ratings and reviews
- Comparing and filtering movies based on ratings, genres, or release date
- Getting concise, consolidated answers to movie-related queries
- Interacting with scattered data without a chat/QA interface

---

## 4. Product Goals

- Eliminate the hassle of manually browsing for reviews on multiple sites
- Allow users to ask, retrieve, and compare ratings/reviews via chat
- Provide real-time, structured, and relevant movie information
- Help new technologists learn agentic RAG architecture hands-on

---

## 5. Key Features

**A. Review Scraping & Ingestion**

- Scrape movie names, ratings, reviews from IMDB & BookMyShow or any other Platform
- Automate regular/triggered scraping with scheduler agent

**B. Data Cleaning & Preprocessing**

- Normalize, deduplicate, and structure review data (movie title, year, rating, top reviews)
- Remove ads/unrelated text; handle multiple languages if present

**C. Embedding & Indexing**

- Embed and index structured review data using a vector database (e.g., Chroma/FAISS)

**D. Agentic RAG Chat Retrieval**

- Natural language chat UI for asking review-related questions
- Retrieve, filter, and synthesize relevant movie data using retrieval-augmented generation

**E. User-Centric Simplicity**

- Beginner-friendly, documented agent workflows
- Focus on code clarity, modularity, and easy expansion

---

## 6. Agentic System Architecture

| Module/Agent | Description |
| --- | --- |
| Scraping Agent | Crawls IMDB/BookMyShow or equivalent for ratings, titles, reviews (Requests/BS/Playwright) |
| Scheduler Agent | Triggers scraping at scheduled intervals |
| Preprocessing Agent | Cleans, de-duplicates, and structures scraped review data |
| Embedding Agent | Converts review text into vector embeddings for similarity search |
| Vector DB Agent | Stores and retrieves movies/reviews by semantic similarity |
| Retrieval Agent | Locates relevant movie/rating/review data for user queries |
| Generation Agent | Synthesizes and explains results using LLM (OpenAI) |

---

## 7. User Journey

1. **Onboarding**
    - User visits the platform and sees instructions/tutorial
2. **Review Capture**
    - Agents scrape and preprocess review data on schedule or user demand
3. **Query/Chat**
    - User types questions like “Show me movies above 4 stars released this month” or “What’s the rating for Jawan?”
    - System retrieves and summarizes results using RAG/LLM
4. **Results**
    - User receives concise, up-to-date answers, with movie details and review snippets
    - Optionally, user can view links to source sites for full reviews

---

## 8. Tech Stack

- **Frontend:** React (chat interface, result cards)
- **Backend:** FastAPI (RESTful APIs for orchestration)
- **Agents/Orchestration:** LangChain & LangGraph
- **Embeddings/Storage:** Chroma or FAISS DB
- **LLM:** OpenAI, Gemini or any open-source LLM
- **Scraping:** BeautifulSoup, Requests, Playwright/Selenium (for dynamic pages)