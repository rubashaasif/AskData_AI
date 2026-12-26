
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-oss-120b")


def ask_ai(question, dataset_analysis):

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": """
                You are AskData AI, a helpful data analysis assistant.
                Explain dataset analysis results in simple language.
                Use only the provided dataset information.
                Do not invent statistics or values.
                """
            },
            {
                "role": "user",
                "content": f"""
                Dataset Analysis:
                {dataset_analysis}

                User Question:
                {question}
                """
            }
        ]
    )

    return response.choices[0].message.content
