SELECT trade_time, price, quantity
FROM streaming.crypto_trades
ORDER BY trade_time DESC
LIMIT 50;
