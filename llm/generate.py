from groq import Groq
from dotenv import load_dotenv

import os
import json
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API"))

def refineThroughLLM(data):

    result = ""
    completion = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
        {
            "role": "user",
            "content": f"take the data: {data}, and make a clear clean Json formate from this"
        }
        ],
        temperature=1,
        max_completion_tokens=1192,
        top_p=1,
        reasoning_effort="medium",
        stream=True,
        stop=None
    )

    for chunk in completion:
        print(chunk.choices[0].delta.content or "", end="")
        result = chunk.choices[0].delta.content

    return result