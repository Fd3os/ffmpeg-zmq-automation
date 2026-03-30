-- Professional Legal Citation Database Schema
-- Designed for high-speed retrieval and data integrity.

CREATE TABLE IF NOT EXISTS judgments (
    id SERIAL PRIMARY KEY,
    court_name VARCHAR(255) NOT NULL,
    judgment_title TEXT NOT NULL,
    judgment_date DATE,
    citation_text VARCHAR(100) UNIQUE,
    full_text TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Optimization: Index for sub-2-second citation queries
CREATE INDEX IF NOT EXISTS idx_citation ON judgments(citation_text);
CREATE INDEX IF NOT EXISTS idx_date ON judgments(judgment_date);

-- Example for Daily Cause List tracking
CREATE TABLE IF NOT EXISTS daily_cause_list (
    id SERIAL PRIMARY KEY,
    court_name VARCHAR(255),
    listing_date DATE,
    case_details JSONB,
    scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
