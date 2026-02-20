import yfinance as yf
import pandas as pd
import feedparser
import requests
from urllib.parse import quote
from utils import ensure_directories, save_to_raw, clean_merged_data

def fetch_stock_data(ticker="ETERNAL.NS", period="1mo"):
    ensure_directories()
    print(f"Fetching {ticker} data...")
    
    try:
        t = yf.Ticker(ticker)
        data = t.history(period=period)
        
        if data.empty:
            print(f"✗ No data for {ticker}.")
            return pd.DataFrame()

        df = data[['Close']].reset_index()
        df.columns = ['Date', 'Close_Price']
        df['Date'] = pd.to_datetime(df['Date']).dt.date

        save_to_raw(df, f"{ticker}_stocks")
        return df
    except Exception as e:
        print(f"Stock Error: {e}")
        return pd.DataFrame()



def fetch_news_data(query="Zomato"):
    print(f"Fetching news for '{query}' via RSS...")
    encoded_query = quote(query)
    rss_url = f"https://news.google.com/rss/search?q={encoded_query}+when:60d&hl=en-IN&gl=IN&ceid=IN:en"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36'
    }

    try:
        response = requests.get(rss_url, headers=headers, timeout=15)
        
        feed = feedparser.parse(response.content)
        
        news_data = []
        for entry in feed.entries:
            try:
                date_obj = pd.to_datetime(entry.published).date()
                news_data.append({
                    "Date": date_obj,
                    "Headline": entry.title
                })
            except: continue

        df = pd.DataFrame(news_data)
        
        if not df.empty:
            df = df.sort_values('Date')
            df = df.groupby('Date').head(5) 
            df = df.groupby('Date')['Headline'].apply(lambda x: ' | '.join(x)).reset_index()
            print(f"✓ Processed {len(df)} days of news.")
            return df
        else:
            print("✗ No news found.")
            return pd.DataFrame()

    except requests.exceptions.Timeout:
        print("✗ Error: Google News took too long to respond. Try reducing the 'when' range.")
        return pd.DataFrame()
    except Exception as e:
        print(f"✗ News Error: {e}")
        return pd.DataFrame()

if __name__ == "__main__":
    stock_df = fetch_stock_data()
    news_df = fetch_news_data()

    if not news_df.empty and not stock_df.empty:
        final_df = pd.merge(stock_df, news_df, on='Date', how='left')
        final_df = clean_merged_data(final_df)
        final_df.to_csv('data/processed/zomato_final_analysis.csv', index=False)
        print("✓ Final merged data saved to: data/processed/zomato_final_analysis.csv")