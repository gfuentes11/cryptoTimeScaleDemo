SELECT
    MIN(price) AS min_price,
    MAX(price) AS max_price,
    AVG(price)::numeric(10,2) AS avg_price,
    COUNT(*) AS trade_count
FROM streaming.crypto_trades
WHERE trade_time > NOW() - INTERVAL '24 hours';