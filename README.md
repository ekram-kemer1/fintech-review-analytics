# Fintech Review Analytics

## Overview
Customer experience analytics for Ethiopian fintech apps using Google Play Store reviews.

## Banks Analyzed
- Commercial Bank of Ethiopia
- Bank of Abyssinia
- Dashen Bank

## Methodology
- Scraped reviews using google-play-scraper
- Collected review text, ratings, dates, and app names
- Cleaned missing and duplicate data
- Normalized dates

## Tools
- Python
- Pandas
- Google Play Scraper
- Transformers
- Scikit-learn

## Data Quality
- Removed duplicates
- Removed missing values
- Standardized dates

## Limitations
- Some apps may return fewer reviews
- Rate limiting may occur
PostgreSQL Database Design

This project uses a PostgreSQL relational database to store and manage customer review data for fintech analysis.

 Database Schema

The database consists of two main tables:

1. Banks Table

Stores unique bank names.

CREATE TABLE banks (
    bank_id SERIAL PRIMARY KEY,
    bank_name VARCHAR(100) UNIQUE NOT NULL
);
2. Reviews Table

Stores customer reviews and sentiment results.

CREATE TABLE reviews (
    review_id SERIAL PRIMARY KEY,
    review TEXT,
    rating INT,
    date DATE,
    source VARCHAR(50),
    sentiment_label VARCHAR(20),
    sentiment_score FLOAT,
    bank_id INT,
    FOREIGN KEY (bank_id) REFERENCES banks(bank_id)
);
Data Insertion Process

Data was inserted into PostgreSQL using Python (Pandas + SQLAlchemy).

Example workflow:
Cleaned dataset loaded in Pandas
Banks inserted into banks table
Reviews inserted into reviews table with sentiment results
🔗 Python → PostgreSQL Connection
from sqlalchemy import create_engine

engine = create_engine("postgresql://username:password@localhost:5432/fintech_db")
df.to_sql("reviews", engine, if_exists="append", index=False)
✔️ Validation Queries

The following SQL queries were used to confirm successful insertion:

Check banks table:
SELECT * FROM banks LIMIT 10;
Check reviews table:
SELECT * FROM reviews LIMIT 10;
Count records:
SELECT COUNT(*) FROM reviews;
SELECT COUNT(*) FROM banks;
Check relationship:
SELECT r.review, b.bank_name
FROM reviews r
JOIN banks b ON r.bank_id = b.bank_id
LIMIT 10;
📌 Summary
PostgreSQL used for structured storage
Normalized schema implemented (banks ↔ reviews)
Data successfully inserted and validated
Ready for analysis and visualization
