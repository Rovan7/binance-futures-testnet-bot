
from binance.client import Client
import logging

API_KEY = "YOUR_API_KEY"
API_SECRET = "YOUR_API_SECRET"

logging.basicConfig(
    filename="trade.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def connect_client():
    return Client(API_KEY, API_SECRET, testnet=True)

def place_order(symbol="BTCUSDT", side="BUY", quantity=0.001):
    try:
        client = connect_client()
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )
        logging.info(f"Order successful: {order}")
        print("Order placed successfully!")
        return order
    except Exception as error:
        logging.error(f"Order failed: {error}")
        print("Order failed:", error)

if __name__ == "__main__":
    print("Placing test trade on Binance Futures Testnet...")
    place_order()
