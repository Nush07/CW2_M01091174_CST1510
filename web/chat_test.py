import os
from openai import OpenAI

api_key = os.getenv("GEMINI_API_KEY")  # uses the env variable i just set
client = OpenAI(api_key=api_key)

completion = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Hello! What is AI?"}
    ]
)

print(completion.choices[0].message.content)
