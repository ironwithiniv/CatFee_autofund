import logging
import requests
import asyncio
from src.config import settings
from src.catfee_client import get_account_info
from src.notifier import notify_admin


logging.basicConfig(
    filename="logs/autofund.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def send_trx(to_address: str, amount: float):
    payload = {
        "privateKey": settings.tron_private_key,
        "toAddress": to_address,
        "amount": int(amount * 1_000_000)
    }
    resp = requests.post("https://api.trongrid.io/wallet/easytransferbyprivate", json=payload)
    if resp.status_code == 200:
        logging.info(f"✅ Sent {amount} TRX to {to_address}")
        return True
    else:
        logging.error(f"❌ Failed to send TRX: {resp.text}")
        return False


async def monitor():
    while True:
        try:
            balance = float(get_account_info()["data"]["balance"])
            logging.info(f"Current CatFee balance: {balance} TRX")
            if balance < settings.min_catfee_balance:
                await notify_admin(f"⚠️ Low balance detected: {balance} TRX. Sending top-up...")
                success = send_trx(settings.catfee_recharge_address, settings.topup_amount)
                if success:
                    await notify_admin(f"✅ Sent {settings.topup_amount} TRX to CatFee recharge address.")
                else:
                    await notify_admin("❌ Failed to send TRX top-up.")
            await asyncio.sleep(settings.check_interval)
        except Exception as e:
            logging.error(str(e))
            await notify_admin(f"❌ Error in AutoFund: {e}")
            await asyncio.sleep(60)


if __name__ == "__main__":
    asyncio.run(monitor())

