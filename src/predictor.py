import pandas as pd
import os
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from utils import ensure_directories

def run_predictor():
    ensure_directories()
    analyzer = SentimentIntensityAnalyzer()

    processed_path = 'data/processed/zomato_final_analysis.csv'
    
    if not os.path.exists(processed_path):
        print(f"✗ Error: {processed_path} not found. Run scraper.py first!")
        return
        
    print(f"Loading merged data for analysis: {processed_path}")
    df = pd.read_csv(processed_path)

    if 'Headline' not in df.columns:
        print(f"✗ Column Error! Headlines missing. Columns found: {df.columns.tolist()}")
        return

    print("Analyzing sentiment...")
    def get_sentiment(text):
        if pd.isna(text) or text == "No significant news":
            return 0.0
        return analyzer.polarity_scores(text)['compound']

    df['Sentiment_Score'] = df['Headline'].apply(get_sentiment)

    df['Daily_Return'] = df['Close_Price'].pct_change()

    df.to_csv('data/processed/zomato_final_analysis.csv', index=False)
    print("✓ Sentiment Analysis complete.")
    
    correlation = df['Sentiment_Score'].corr(df['Daily_Return'])
    print(f"--- Correlation (Sentiment vs Price Change): {correlation:.4f} ---")

if __name__ == "__main__":
    run_predictor()