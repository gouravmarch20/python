from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()  # loads from project root

client = OpenAI()

response = client.responses.create(
    model="gpt-4.1-mini",
    input="Write a script that prints hello world"
)

print(response.output_text)
