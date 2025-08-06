SELECT time_bucket('1 minute', trade_time) AS minute,
       AVG(price)::numeric(10,2) AS avg_price
FROM streaming.crypto_trades
WHERE trade_time > NOW() - INTERVAL '24 hours'
GROUP BY minute
ORDER BY minute;
