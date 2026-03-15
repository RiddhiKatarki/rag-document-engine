from openai import OpenAI
from app.config import settings

client = OpenAI(
    api_key=settings.REDPILL_API_KEY,
    base_url="https://api.redpill.ai/v1"
)

def generate(prompt):

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content