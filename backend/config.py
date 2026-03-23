import os


MODEL_PATH = "models/fusion/fusion_model_new.pkl"
THRESHOLD = 0.50  # can tune later

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:password@localhost:5433/dysditect_db"
)