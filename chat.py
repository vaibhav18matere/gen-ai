from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()
# print(os.getenv("OPENAI_API_KEY"))


client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

response = client.chat.completions.create(
    temparature=0.5,
    max_tokens=200,
    model="gpt-4",
    messages=[{"role": "user", "content": "How many colors have in rainbow? Sujata is asking.."}] 
    #  Zero shot prommpting
)

print(response.choices[0].message.content)