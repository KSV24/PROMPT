from groq import Groq
import os
from dotenv import load_dotenv
from prompts import get_prompt
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print("API key not found!")
    exit()
client = Groq(api_key=api_key)
prompt = get_prompt()
response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[{"role": "user", "content": prompt}]
)
answer = response.choices[0].message.content
print("\nPrompt:\n", prompt)
print("\nResponse:\n", answer)