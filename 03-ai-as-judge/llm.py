from dotenv import load_dotenv
from groq import Groq


load_dotenv()  # reads the key from .env
client = Groq()  # finds GROQ_API_KEY by itself


def ask_model(prompt: str) -> str:

    response = client.chat.completions.create(
        # model="openai/gpt-oss-20b",
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}],
    )

    return response.choices[0].message.content
