import os
from dotenv import load_dotenv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent

for env_path in (PROJECT_ROOT / ".env", PROJECT_ROOT / ".venv" / ".env"):
    if env_path.is_file():
        load_dotenv(env_path)
        break

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
