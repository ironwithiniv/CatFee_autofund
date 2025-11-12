from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    private_bot_token: str
    admin_user_id: int
    catfee_api_key: str
    catfee_recharge_address: str
    tron_payment_address: str
    tron_private_key: str
    min_catfee_balance: float
    topup_amount: float
    check_interval: int

    class Config:
        env_file = ".env"


settings = Settings()

