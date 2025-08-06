# Crypto TimescaleDB Demo with TigerCloud

A real-time cryptocurrency trading data pipeline using TigerCloud's TimescaleDB service, Binance.US WebSocket streams, and local Metabase for visualization.

## Architecture Overview

This project demonstrates a modern time-series data pipeline architecture:
- **TigerCloud TimescaleDB**: Cloud-hosted PostgreSQL with TimescaleDB extension
- **Binance.US WebSocket**: Real-time BTC/USDT trade stream
- **Local Metabase**: Dashboard and analytics interface
- **Python Streaming Job**: Async data ingestion service

## Project Genesis & Setup Journey

### Why Crypto Data?

Cryptocurrency trading data was chosen for this demonstration because it represents one of the most time-intensive data streams available:

- **High frequency**: Thousands of trades per minute
- **Real-time requirements**: Market data becomes stale within seconds
- **Perfect for TimescaleDB**: Continuous time-series data with natural time-based partitioning
- **Always available**: 24/7 market activity provides consistent data flow for testing

### TigerCloud Setup Experience

#### Why TigerCloud?

TigerCloud makes TimescaleDB deployment incredibly straightforward. Their platform provides:

- **One-click TimescaleDB deployment**: No complex configuration needed
- **Intuitive web interface**: Clean, user-friendly dashboard for database management
- **Connection examples**: The platform shows you exactly how to connect with Python, including ready-to-use connection strings
- **Automatic SSL configuration**: Secure connections out of the box
- **Hypertable management**: Easy creation and management of time-series optimized tables

#### Step-by-Step Setup Process

**Phase 1: TigerCloud Database Provisioning**

1. **Created TigerCloud Account**: Signed up and accessed the clean, intuitive dashboard
2. **One-Click Deployment**: Selected TimescaleDB from the available options
3. **Instance Provisioning**: TigerCloud automatically configured the PostgreSQL instance with TimescaleDB extensions
4. **Connection String**: The platform immediately provided a ready-to-use connection string with SSL configuration

**Phase 2: Database Schema Setup**

Once the TigerCloud instance was ready, I connected and ran the schema setup:

1. **Connected using provided credentials**: TigerCloud's connection examples made this seamless
2. **Created the streaming schema**: Organized tables under a dedicated namespace
3. **Designed the crypto_trades table**: Optimized for high-frequency trade data
4. **Created hypertable**: Leveraged TimescaleDB's time-series optimization
5. **Added retention policy**: Automated old data cleanup for cost management

**Phase 3: API Key & Data Source**

1. **Binance.US WebSocket**: Selected for reliable, high-frequency trade data
2. **No API key required**: WebSocket streams are publicly available
3. **BTC/USDT pair**: Chose the highest volume trading pair for maximum data throughput

**Phase 4: Streaming Service Development**

1. **Python async implementation**: Built WebSocket client with database integration
2. **Error handling**: Added robust connection recovery and data validation
3. **Duplicate prevention**: Implemented `ON CONFLICT` handling for data integrity
4. **Local testing**: Verified data flow before scaling up

**Phase 5: Local Dashboard Setup**

1. **Docker Compose**: Simplified Metabase deployment
2. **Database connection**: Used TigerCloud connection details in Metabase
3. **Query development**: Created analytics queries for real-time insights

### Database Schema Implementation

After connecting to the TigerCloud instance, I executed the following setup script to create the optimized time-series structure:

```sql
-- Hypertable setup for time-series optimization
CREATE SCHEMA IF NOT EXISTS streaming;

CREATE TABLE streaming.crypto_trades (
    trade_id BIGINT NOT NULL,
    symbol TEXT NOT NULL,
    price NUMERIC(18,8) NOT NULL,
    quantity NUMERIC(18,8) NOT NULL,
    trade_time TIMESTAMPTZ NOT NULL,
    PRIMARY KEY (trade_time, trade_id)
);

-- Convert to hypertable for time-series optimization
SELECT create_hypertable('streaming.crypto_trades', 'trade_time', if_not_exists => TRUE);

-- Add retention policy (optional)
SELECT add_retention_policy('streaming.crypto_trades', INTERVAL '30 days');
```

## Replicating This Setup

### Prerequisites

- Python 3.8+
- Docker (for local Metabase)
- TigerCloud account (for TimescaleDB instance)

### Step-by-Step Replication

**1. Set up TigerCloud TimescaleDB**
   - Create account at TigerCloud
   - Deploy TimescaleDB instance (one-click process)
   - Note down the connection string provided

**2. Clone and setup local environment**
   ```bash
   git clone <repository-url>
   cd cryptoTimeScaleDemo
   python -m venv cryptoProject
   source cryptoProject/bin/activate  # On macOS/Linux
   pip install -r requirements.txt
   ```

**3. Configure database connection**
   ```bash
   # Create .env file with your TigerCloud connection string
   echo 'PG_CONNECTION="your-tigercloud-connection-string"' > .env
   ```

**4. Initialize database schema**
   ```bash
   # Connect to your TigerCloud instance and run the schema setup
   psql "your-connection-string" -f src/db_setup.sql
   ```

**5. Start local Metabase**
   ```bash
   docker-compose up -d
   ```
   Access Metabase at `http://localhost:3000`

**6. Launch the streaming service**
   ```bash
   python src/stream_to_db.py
   ```

### Development Insights

**Why This Architecture Works:**

- **Separation of concerns**: TigerCloud handles database scaling, local setup handles analytics
- **Cost optimization**: Only pay for cloud resources that scale with data volume
- **Development speed**: TigerCloud's interface eliminates database administration overhead
- **Real-time capability**: WebSocket + TimescaleDB hypertables = millisecond data ingestion

## Project Structure

```
cryptoTimeScaleDemo/
│
├── docker-compose.yml          # Local Metabase deployment
├── .env                        # TigerCloud connection string
├── requirements.txt            # Python dependencies
├── src/
│   ├── db_setup.sql           # TimescaleDB schema and hypertable setup
│   └── stream_to_db.py        # Real-time data streaming service
├── dashboard/                 # Metabase SQL queries
│   ├── RecentTrades.SQL       # Recent trades query
│   ├── priceStatistics.sql    # Price analytics
│   └── priceOverTimeOneMinBuckets.sql  # Time-bucketed price data
└── cryptoProject/             # Python virtual environment
```

## Data Pipeline

### Real-time Data Ingestion

The streaming service (`src/stream_to_db.py`) connects to Binance.US WebSocket and processes:
- Trade ID, Symbol, Price, Quantity
- Millisecond-precision timestamps
- Automatic duplicate handling with `ON CONFLICT`

### Time-series Optimization

TigerCloud's TimescaleDB provides:
- **Hypertables**: Automatic partitioning by time
- **Compression**: Efficient storage for historical data
- **Retention policies**: Automatic data lifecycle management

### Analytics Queries

Pre-built queries for common analytics:
- Recent trades monitoring
- Price statistics (min/max/avg)
- Time-bucketed aggregations for trend analysis

## Metabase Dashboard

Connect Metabase to your TigerCloud instance using the connection details from your `.env` file:

1. Open Metabase at `http://localhost:3000`
2. Add a PostgreSQL database connection
3. Use the connection string components from your TigerCloud instance
4. Import the SQL queries from the `dashboard/` folder

## Key Benefits

- **Scalable**: TimescaleDB handles time-series data efficiently
- **Real-time**: WebSocket streaming provides live data updates
- **Cloud-managed**: TigerCloud handles database maintenance and scaling
- **Cost-effective**: Pay-as-you-scale pricing model
- **Developer-friendly**: Excellent tooling and documentation

## Next Steps

- Add more cryptocurrency pairs
- Implement alerting for price movements
- Create additional dashboard visualizations
- Set up automated data quality monitoring
