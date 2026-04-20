import yfinance as yf
import time
import os

def clear_screen():
    os.system('clear')

def market_tracker():
    assets = ["BTC-USD", "ETH-USD", "DOGE-USD", "TSLA"]
    previous_prices = {asset: 0 for asset in assets}
    
    while True:
        clear_screen()
        print("\033[95m" + "=" * 60 + "\033[0m")
        print("   💎 \033[1mÖYKÜ | REAL-TIME FINANCIAL TERMINAL\033[0m 💎")
        print(f"   System Time: {time.strftime('%H:%M:%S')} | Location: Alanya")
        print("\033[95m" + "=" * 60 + "\033[0m")
        print(f"{'ASSET':<15} {'PRICE':<15} {'STATUS':<10}")
        print("-" * 60)

        for asset in assets:
            try:
                data = yf.Ticker(asset).history(period="1d")
                current_price = round(data['Close'].iloc[-1], 2)
                
                if previous_prices[asset] == 0:
                    color = "\033[94m" 
                    status = "•"
                elif current_price > previous_prices[asset]:
                    color = "\033[92m"
                    status = "▲"
                elif current_price < previous_prices[asset]:
                    color = "\033[91m" 
                    status = "▼"
                else:
                    color = "\033[0m"  
                    status = "="

                print(f"{asset:<15} {color}${current_price:<14}\033[0m {status}")
                previous_prices[asset] = current_price
                
            except:
                print(f"{asset:<15} \033[93mWaiting for Connection...\033[0m")

        print("-" * 60)
        print("\033[90m[!] Data source: Yahoo Finance | Updated every 10s\033[0m")
        print("\033[90m[!] Press Ctrl+C in terminal to exit.\033[0m")
        
        time.sleep(10)

if __name__ == "__main__":
    market_tracker()
