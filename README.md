# CatFee AutoFund Service

A standalone Python service that automatically monitors and tops up a CatFee account with TRX from a specified wallet. Runs headlessly and sends private Telegram alerts to the owner when actions occur.

## 🧩 Features

- **Balance Monitoring**: Uses CatFee API to fetch current balance and triggers top-up when balance drops below threshold
- **Auto Top-Up**: Sends TRX from admin's TRON wallet to CatFee recharge address automatically
- **Private Telegram Notifications**: Uses aiogram to notify admin about balance checks, auto top-ups, and errors
- **Dockerized Deployment**: Runs as a containerized service with periodic balance checks

## 📦 Project Structure

```
catfee-autofund/
├── src/
│   ├── autofund.py          # main service loop
│   ├── notifier.py          # Telegram notifier (aiogram)
│   ├── catfee_client.py     # simple CatFee API wrapper
│   ├── config.py            # pydantic settings from .env
├── logs/
│   └── autofund.log
├── .env.example
├── Dockerfile
├── Makefile
├── README.md
├── requirements.txt
```

## ⚙️ Configuration

Copy `.env.example` to `.env` and fill in your credentials:

```bash
cp .env.example .env
```

Required environment variables:
- `PRIVATE_BOT_TOKEN`: Telegram bot token for notifications
- `ADMIN_USER_ID`: Your Telegram user ID
- `CATFEE_API_KEY`: Your CatFee API key
- `CATFEE_RECHARGE_ADDRESS`: CatFee recharge address (TRON address)
- `TRON_PAYMENT_ADDRESS`: Your TRON wallet address
- `TRON_PRIVATE_KEY`: Your TRON wallet private key
- `MIN_CATFEE_BALANCE`: Minimum balance threshold (TRX)
- `TOPUP_AMOUNT`: Amount to top up when balance is low (TRX)
- `CHECK_INTERVAL`: Interval between balance checks (seconds)

## 🚀 Usage

### Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run the service
make run
```

### Docker Deployment

```bash
# Build the Docker image
make build

# Start the service
make start

# View logs
make logs
```

## 🔒 Security

- `.env` file is excluded from git via `.gitignore`
- Private keys and sensitive data should never be committed
- The service only responds to the configured `ADMIN_USER_ID`

## 📝 Logging

All activity is logged to `logs/autofund.log` with timestamps and log levels.

## 🔄 How It Works

1. The service runs in a continuous loop
2. Periodically checks CatFee account balance via API
3. If balance is below `MIN_CATFEE_BALANCE`, it triggers a top-up
4. Sends TRX from your wallet to CatFee recharge address
5. Sends Telegram notifications for all actions and errors
6. Waits for `CHECK_INTERVAL` seconds before next check

## 📧 Notifications

The service sends Telegram notifications for:
- Balance checks
- Low balance warnings
- Successful top-ups
- Failed transactions
- Errors and exceptions

## 🛠️ Requirements

- Python 3.12
- Docker (for containerized deployment)
- Telegram bot token
- CatFee API key
- TRON wallet with TRX

## 📄 License

This is a private service for CatFee account management.

