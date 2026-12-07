import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "change-this-development-key")
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + str(BASE_DIR / "database" / "anpr.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = str(BASE_DIR / "static" / "uploads")
    RESULT_FOLDER = str(BASE_DIR / "static" / "results")
    MAX_CONTENT_LENGTH = 250 * 1024 * 1024
    YOLO_MODEL = os.environ.get("YOLO_MODEL", str(BASE_DIR / "models" / "best.pt"))
