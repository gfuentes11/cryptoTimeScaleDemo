import asyncio
import json
import os
import psycopg2
import websockets
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
CONNECTION = os.getenv("PG_CONNECTION")

STREAM_URL = "wss://stream.binance.us:9443/ws/btcusdt@trade"

def test_db_connection():
    """Test database connection and print current time."""
    try:
        with psycopg2.connect(CONNECTION) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT NOW();")
                print(f"[DB] Connection successful! Server time: {cur.fetchone()[0]}")
    except Exception as e:
        print(f"[DB] Connection test failed: {e}")
        raise

def insert_trade(trade):
    """Insert a trade record into TimescaleDB."""
    try:
        with psycopg2.connect(CONNECTION) as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    INSERT INTO streaming.crypto_trades (trade_id, symbol, price, quantity, trade_time)
                    VALUES (%s, %s, %s, %s, to_timestamp(%s / 1000))
                    ON CONFLICT (trade_time, trade_id) DO NOTHING;
                """, (
                    trade.get('t'),  # Trade ID
                    trade.get('s'),  # Symbol
                    trade.get('p'),  # Price
                    trade.get('q'),  # Quantity
                    trade.get('T')   # Trade time (ms -> s)
                ))
        print(f"[DB] Inserted trade_id={trade.get('t')} price={trade.get('p')} qty={trade.get('q')}")
    except Exception as e:
        print(f"[DB] Insert error: {e}")

async def stream_trades():
    """Stream trades from Binance.US WebSocket and insert into DB."""
    print("[WS] Connecting to Binance.US trade stream...")
    try:
        async with websockets.connect(STREAM_URL) as ws:
            print("[WS] Connected successfully!")
            while True:
                try:
                    msg = await ws.recv()
                    trade = json.loads(msg)
                    insert_trade(trade)
                except Exception as e:
                    print(f"[WS] Error processing message: {e}")
    except Exception as e:
        print(f"[WS] Connection error: {e}")

if __name__ == "__main__":
    print("[INIT] Starting Crypto Streamer...")
    test_db_connection()  # Test DB on startup
    asyncio.run(stream_trades())
