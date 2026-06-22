import os
from groq import Groq
from app.core.config import settings
print("GROQ KEY FOUND:", bool(settings.GROQ_API_KEY))
client = Groq(
    api_key=settings.GROQ_API_KEY
)

def generate(prompt,max_tokens=1000):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        max_tokens=max_tokens
    )

    return response.choices[0].message.content

def generate_structured(prompt, max_tokens=1500):
    return generate(prompt, max_tokens=max_tokens)