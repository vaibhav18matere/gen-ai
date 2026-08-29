from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

text = "The Eifel Tower is in Paris, France, and it  is 324 meters tall"

response = client.embeddings.create(
    input=text,
    model="text-embedding-3-small"
)

print("Vector embedding:", response.data[0].embedding)