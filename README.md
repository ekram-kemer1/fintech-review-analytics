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