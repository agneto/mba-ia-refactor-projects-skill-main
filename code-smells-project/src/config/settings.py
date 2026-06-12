import os

class Settings:
    SECRET_KEY = os.getenv("SECRET_KEY", "minha-chave-super-secreta-123")
    DEBUG = os.getenv("DEBUG", "True").lower() == "true"
    DATABASE_PATH = os.getenv("DATABASE_PATH", "loja.db")
    PORT = int(os.getenv("PORT", 5000))

    # Constantes para regras de negócio
    DISCOUNT_THRESHOLD_HIGH = 10000
    DISCOUNT_THRESHOLD_MEDIUM = 5000
    DISCOUNT_THRESHOLD_LOW = 1000

    DISCOUNT_RATE_HIGH = 0.10
    DISCOUNT_RATE_MEDIUM = 0.05
    DISCOUNT_RATE_LOW = 0.02

settings = Settings()
