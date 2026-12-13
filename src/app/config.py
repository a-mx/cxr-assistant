from dotenv import load_dotenv
from pathlib import Path
import yaml
import os
load_dotenv()
class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")

    DB_HOST=os.getenv("DB_HOST")
    DB_PORT=os.getenv("DB_PORT")
    DB_USER=os.getenv("DB_USER")
    DB_NAME=os.getenv("DB_NAME")
    DB_PASSWORD=os.getenv("DB_PASSWORD")

    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///app.db")

    ARGON2_TYPE="ID"
    ARGON2_ROUNDS=4
    ARGON2_MEMORY_COST=65536
    ARGON2_PARALLELISM=4
    ARGON2_HASH_LEN=32
    ARGON2_SALT_LEN=16
    EXAMPLE_PASSWORD_HASH = "$argon2id$v=19$m=65536,t=4,p=4$O6eU0vo/R4jx3puz9n4PoQ$8dVfA6iA4xl1vl6ulw3R7z60nwRdqIDOk6vnZG7qmiE"

    INFERENCE_URL = os.getenv("INFERENCE_URL")
    INFERENCE_API_TOKEN = os.getenv("INFERENCE_API_TOKEN")

    MAX_CONTENT_LENGTH = 100 * 1024 * 1024

    ROOT_DIR = Path(__file__).resolve().parents[2]

    SRC_DIR = ROOT_DIR.joinpath("src")

    PROMPT_FILENAME = "radiology_report.txt"
    PROMPT_PATH = SRC_DIR.joinpath("prompts").joinpath(PROMPT_FILENAME)
    
    DATA_DIR = ROOT_DIR.joinpath("data")
    UPLOAD_DIR = DATA_DIR.joinpath("uploads")

    MODEL_DIR = ROOT_DIR.joinpath("models")

    INDEX_DIR = DATA_DIR.joinpath('index')

    IMAGES_INDEX_PATH = INDEX_DIR.joinpath('images.index')
    DICOM_IDS_PATH = INDEX_DIR.joinpath("dicom_idx.json")

    CONFIG_PATH = ROOT_DIR.joinpath("config.yaml")
    with open(CONFIG_PATH, 'r', encoding='utf-8') as f:
        try:
            cfg = yaml.safe_load(f)
        except yaml.YAMLError as e:
            print(e)

    TOP_K = cfg["top_k"]

    GENERATOR_MODEL_PATH = MODEL_DIR.joinpath(cfg["generator_model"])

if __name__ == "__main__":
    pass