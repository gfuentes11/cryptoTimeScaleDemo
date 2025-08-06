-- Optional: Create a schema for organization
CREATE SCHEMA IF NOT EXISTS streaming;

DROP TABLE IF EXISTS streaming.crypto_trades;

CREATE TABLE streaming.crypto_trades (
    trade_id BIGINT NOT NULL,
    symbol TEXT NOT NULL,
    price NUMERIC(18,8) NOT NULL,
    quantity NUMERIC(18,8) NOT NULL,
    trade_time TIMESTAMPTZ NOT NULL,
    PRIMARY KEY (trade_time, trade_id)
);

SELECT create_hypertable('streaming.crypto_trades', 'trade_time', if_not_exists => TRUE);
SELECT add_retention_policy('streaming.crypto_trades', INTERVAL '30 days');

