# Veloria Tech ML Internship Assignment

## Overview

This project consists of three tasks:

1. Web Scraping Cricket Match Data
2. Machine Learning Match Prediction Model
3. Semantic Search Using Vector Embeddings (RAG)

The project was implemented using Python, BeautifulSoup, Pandas, Scikit-learn, Sentence Transformers, and ChromaDB.

# Task 1 — Web Scraping

## Objective

The objective of Task 1 was to scrape cricket match data from ESPN Cricinfo Statsguru and scorecard pages.

The scraper collected information for the last 10 completed matches between India and Australia.

## Information Collected

The following data was extracted:

● Match date
● Team 1 name
● Team 2 name
● Venue
● Match winner
● Top scorer
● Top scorer runs

## Technologies Used

● Python
● requests
● BeautifulSoup
● pandas

## How It Works

1. The scraper accesses the ESPN Cricinfo Statsguru results page.
2. It extracts the scorecard links for the last 10 completed matches.
3. Each scorecard page is visited individually.
4. Match details and batting data are extracted.
5. The highest scorer is calculated using Python logic.
6. The final data is stored in `match_data.csv`.

## How to Run
python scraper.py


# Task 2 — Machine Learning Prediction Model

## Objective

The goal of Task 2 was to build a machine learning model that predicts the winning team of a cricket match using historical IPL data.

## Dataset Used

A Kaggle IPL dataset was used because the 10 scraped matches from Task 1 were too small for reliable machine learning training.

## Features Used

The following features were used for prediction:

● team1
● team2
● toss_winner
● toss_decision
● venue

## Target Variable

● winner

## Algorithms Used

### 1. Logistic Regression

Used as a baseline machine learning algorithm because it is simple and easy to interpret.

### 2. Random Forest

Used because it handles categorical and nonlinear data effectively.

### 3. XGBoost

Used because it is an advanced boosting algorithm that performs well on structured/tabular datasets.

## Evaluation Metrics

The following metrics were used:

● Accuracy Score
● F1 Score
● Confusion Matrix

## Final Results

| Model               | Accuracy | F1 Score |
| ------------------- | -------- | -------- |
| Logistic Regression | 21.9%    | 19.5%    |
| Random Forest       | 43.1%    | 43.5%    |
| XGBoost             | 47.2%    | 47.1%    |

## Best Model

XGBoost achieved the best performance.

● Accuracy: 47.2%
● F1 Score: 47.1%

## How to Run
python model.py

# Task 3 — Semantic Search Using Vector Embeddings (RAG)

## Objective

The goal of Task 3 was to implement a semantic search system using vector embeddings and Retrieval-Augmented Generation (RAG) concepts.

## What Was Built

A semantic cricket match search system was developed using the match data generated in Task 1.

The system allows users to search using natural language queries such as:

● "Show me matches where Australia won"
● "Find matches with high scoring batsmen"
● "Show matches played in Chennai"

The system returns the most semantically relevant cricket matches.

## Technologies Used

● sentence-transformers
● ChromaDB
● pandas

## How It Works

1. Match records from `match_data.csv` are converted into natural language sentences.
2. Sentence embeddings are generated using the `all-MiniLM-L6-v2` model.
3. Embeddings are stored in ChromaDB.
4. User queries are converted into embeddings.
5. Semantic similarity search retrieves the most relevant match records.

## Example Match Sentence

India vs Australia at Chennai on 8 Oct 2023. India won. Top scorer: KL Rahul with 97 runs.


# Libraries Used

● pandas
● requests
● beautifulsoup4
● scikit-learn
● xgboost
● sentence-transformers
● chromadb


# Project Files

● `scraper.py` → Web scraping script
● `match_data.csv` → Scraped cricket match dataset
● `model.py` → Machine learning prediction model
● `rag_search.py` → Semantic search system
● `README.md` → Project documentation

## Challenges Faced

1. Dynamic Website Structure
ESPN Cricinfo uses changing HTML structures and utility CSS classes, so stable selectors had to be chosen carefully.

2. Extracting Top Scorer
There was no direct selector for the top scorer. All batting rows had to be scraped and compared using Python logic.

3. Small Dataset for ML
The Task 1 dataset contained only 10 matches, which was too small for reliable machine learning training. Therefore, a larger Kaggle IPL dataset was used for Task 2.

4. Semantic Search Relevance
Since semantic search uses similarity instead of exact keyword matching, some search results were semantically related but not exact matches.

## Install All Dependencies

Run the following commands before executing the project:

pip install pandas
pip install requests
pip install beautifulsoup4
pip install scikit-learn
pip install xgboost
pip install sentence-transformers
pip install chromadb

# Conclusion

This project demonstrates:

● Web scraping
● Data preprocessing
● Machine learning model training
● Model evaluation
● Vector embeddings
● Semantic search
● Retrieval-Augmented Generation (RAG)

The project combines traditional machine learning with modern AI retrieval techniques.
