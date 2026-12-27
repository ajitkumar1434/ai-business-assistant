from openai import OpenAI
from config import OPENAI_API_KEY

def ask_ai(question):
    if not OPENAI_API_KEY:
        raise RuntimeError(
            "OPENAI_API_KEY is not configured. Add it to .env or .venv/.env."
        )

    client = OpenAI(api_key=OPENAI_API_KEY)
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=question
    )

    return response.output_text
