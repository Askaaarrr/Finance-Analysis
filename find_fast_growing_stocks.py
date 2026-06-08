import yfinance as yf
import pandas as pd

def get_fast_growing_stocks(tickers, top_n=10):
    print(f"Fetching data for {len(tickers)} tickers...")
    data = []

    for ticker in tickers:
        try:
            tkr = yf.Ticker(ticker)
            info = tkr.info

            # Extract growth metrics
            revenue_growth = info.get('revenueGrowth', None)
            earnings_growth = info.get('earningsGrowth', None)
            market_cap = info.get('marketCap', None)
            sector = info.get('sector', 'Unknown')
            name = info.get('shortName', ticker)

            if revenue_growth is not None or earnings_growth is not None:
                data.append({
                    'Ticker': ticker,
                    'Name': name,
                    'Sector': sector,
                    'Revenue Growth': revenue_growth if revenue_growth else 0,
                    'Earnings Growth': earnings_growth if earnings_growth else 0,
                    'Market Cap': market_cap if market_cap else 0
                })
        except Exception as e:
            print(f"Failed to fetch data for {ticker}: {e}")

    df = pd.DataFrame(data)

    if df.empty:
        print("No data collected.")
        return df

    # Create a combined growth score for sorting (simple average)
    df['Combined Growth'] = df[['Revenue Growth', 'Earnings Growth']].mean(axis=1)

    # Sort by the combined growth score in descending order
    df_sorted = df.sort_values(by='Combined Growth', ascending=False)

    return df_sorted.head(top_n)

if __name__ == "__main__":
    # Example list of major US stocks across various sectors to screen
    sample_tickers = [
        "AAPL", "MSFT", "GOOGL", "AMZN", "NVDA", "META", "TSLA",
        "BRK-B", "UNH", "V", "JNJ", "WMT", "JPM", "MA", "PG",
        "AVGO", "HD", "CVX", "LLY", "MRK", "PEP", "COST", "KO",
        "ADBE", "CSCO", "CRM", "AMD", "NFLX", "INTC", "QCOM", "SNOW", "PLTR",
        "CRWD", "DDOG", "ZS"
    ]

    print("Starting stock screener for fast-growing companies...")
    top_stocks = get_fast_growing_stocks(sample_tickers, top_n=15)

    if not top_stocks.empty:
        print("\nTop Fast-Growing Stocks:")
        # Format the output to be readable
        pd.options.display.float_format = '{:.2%}'.format
        display_cols = ['Ticker', 'Name', 'Sector', 'Revenue Growth', 'Earnings Growth', 'Combined Growth']
        print(top_stocks[display_cols].to_string(index=False))

        # Save to CSV for the competition
        output_file = 'fast_growing_stocks.csv'
        top_stocks.to_csv(output_file, index=False)
        print(f"\nResults saved to {output_file}")
    else:
        print("Could not find any fast-growing stocks.")
