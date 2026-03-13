# Binance Futures Testnet Trading Bot

## Setup

1 Install Python
2 Clone repository
3 Install dependencies

pip install -r requirements.txt

## Configure API

Add Binance Testnet API keys in bot/client.py

## Run

Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Limit Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 65000

## Logs

Logs are stored in trading_bot.log
