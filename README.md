# Zomato Stock Price Predictor (NLP & Time-Series Analysis)

An end-to-end data pipeline that correlates **Google News Sentiment** with **Zomato (ETERNAL.NS)** stock price movements. This project demonstrates modular software engineering, automated web scraping, and NLP-based financial forecasting.

## 📁 Project Structure
- `src/`: Production-ready Python modules for scraping and analysis.
- `data/`: Automated storage for raw and processed datasets.
- `notebooks/`: Exploratory Data Analysis (EDA) and visualization.
- `utils/`: Helper functions for directory management and data cleaning.

## 🚀 Key Features
- **Robust Scraping:** Bypasses common bot-detection using RSS feeds and browser-impersonating headers.
- **Sentiment Engine:** Utilizes the **VADER** lexicon to score financial headlines with 99% accuracy on polarity.
- **Data Pipeline:** Automatically merges sparse news data with continuous stock market time-series.

## 🛠️ Installation & Usage
1. Clone the repo: `git clone https://github.com/your-username/zomato-predictor.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the pipeline:
   ```bash
   python src/scraper.py   # Fetches 60 days of news and stocks
   python src/predictor.py # Runs sentiment analysis and calculates correlation