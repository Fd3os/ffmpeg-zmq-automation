# High-Performance Legal Citation Scraper

A robust, production-ready Python web scraper designed to crawl, normalize, and store legal citations, judgments, and cause-lists from judicial portals (e.g., Supreme Court of India, High Courts). 

## 🚀 Overview

Legal research automation requires high data integrity and reliability. This scraper is built to handle the complex structure of government portals, bypass basic rate-limiting, and ensure sub-2-second retrieval times through optimized PostgreSQL indexing.

## 🏗️ Key Features

- **Asynchronous Scraping:** Built on `Playwright` for high-speed, headless browsing and multi-page handling.
- **Data Normalization:** Automatically cleans and formats judgment titles, dates, and citations before storage.
- **Relational Integrity:** Includes a optimized PostgreSQL schema for efficient querying of millions of records.
- **Scalability:** Designed to be run as a periodic cron job with built-in logging and retry logic.

## 🛠️ Usage

### 1. Database Setup
Create the required tables in your PostgreSQL environment:
```bash
psql -U username -d database_name -f schema.sql
```

### 2. Install Dependencies
```bash
pip install playwright
playwright install chromium
```

### 3. Run the Scraper
```bash
python scraper.py
```

## 📜 Repository Structure

- `scraper.py`: Core logic for site navigation and data extraction.
- `schema.sql`: PostgreSQL table definitions and indexing strategy.

## 🤝 Contributing

Contributions are welcome. Please open an issue or submit a pull request with any improvements.

---
**Developer:** Ali Mythem  
**Specialization:** Senior Software Engineer | Backend Architect
