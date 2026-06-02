
import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key")
    DEBUG = False

class DevelopmentConfig(Config):
    DEBUG = True
    DATABASE_URL = "sqlite:///data/expense.db"

class TestingConfig(Config):
    TESTING = True
    DATABASE_URL = "sqlite:///:memory:"

class ProductionConfig(Config):
    DATABASE_URL = os.environ.get("DATABASE_URL",
        "postgresql://user:pass@localhost/expense")

config_by_name = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig
}