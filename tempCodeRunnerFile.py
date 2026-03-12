import requests
import pandas as pd

# --- CONFIGURATION ---
API_KEY = 'FCY170GQ393D8LA4'
TICKER = 'TSLA'

def fetch_pulse_data(symbol):
    # 1. Fetch Market News & Sentiment
    news_url = f'https://www.alphavantage.co/query?function=NEWS_SENTIMENT&tickers={symbol}&apikey={API_KEY}'
    news_response = requests.get(news_url).json()
    
    # 2. Fetch Real-Time Price Data
    price_url = f'https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={symbol}&apikey={API_KEY}'
    price_response = requests.get(price_url).json()

    # Extracting News into a readable table
    articles = news_response.get('feed', [])
    news_data = []
    for art in articles[:10]: # Get top 10 recent news
        news_data.append({
            'Title': art['title'],
            'Sentiment_Score': art['overall_sentiment_score'],
            'Sentiment_Label': art['overall_sentiment_label'],
            'URL': art['url']
        })
    
    # Convert to Pandas DataFrame for easy analysis
    df_news = pd.DataFrame(news_data)
    
    # Extract Price
    current_price = price_response.get('Global Quote', {}).get('05. price', 'N/A')

    print(f"--- {symbol} PULSE CHECK ---")
    print(f"Current Price: ${current_price}")
    print("\nRecent News Sentiment:")
    print(df_news[['Title', 'Sentiment_Label']])
    
    return df_news

# Run the fetcher
pulse_df = fetch_pulse_data(TICKER)