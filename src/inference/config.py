import os
from pathlib import Path
from dotenv import load_dotenv
import yaml
load_dotenv()

ROOT_DIR = Path(__file__).resolve().parents[2]

CONFIG_PATH = ROOT_DIR.joinpath("config.yaml")

with open(CONFIG_PATH, 'r', encoding='utf-8') as f:
    try:
        cfg = yaml.safe_load(f)
    except yaml.YAMLError as e:
        print(e)

model = cfg["generator_model"]
prompt = cfg["prompt"]

MODEL_PATH = ROOT_DIR.joinpath("models").joinpath(model)
PROMPT_PATH = ROOT_DIR.joinpath("src").joinpath("prompts").joinpath(prompt)

API_TOKEN = os.getenv("INFERENCE_API_TOKEN")
MAX_UPLOAD_BYTES = 100 * 1024 * 1024
MAX_NEW_TOKENS = 2000