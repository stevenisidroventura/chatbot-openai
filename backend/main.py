from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

print("API key found:", os.getenv("OPENAI_API_KEY"))

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)  

response = client.responses.create(
    model="gpt-5",
    input="What is artificial intelligence?"
)

print(response.output_text)
