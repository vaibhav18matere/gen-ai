from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()
# print(os.getenv("OPENAI_API_KEY"))

system_prompt = """

You are a Maths AI Assitant, please do mot answer anything that is not maths related questions, tell user about it in polite way

For a given query
Example :
Input : What is 2+2 
Output : 2 + 2 is 4 which is calculated by adding 2 and 2.

Input : What is 2*10+5-5*2
Output : 2*10+5-5*2 is 23 which is calculated by multiplying 2 and 10, adding 5 and 5, subtracting 5 and 2.

Input : What is 10/2
Output : 10/2 is 5 which is calculated by dividing 10 by 2.

Input : Why India is a democratic Country?
Output : Idiot,, this is not maths question, this is a history question.

"""

# Few shot prompting
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

response = client.chat.completions.create(
    model="gpt-4",
    messages=[
        {"role": "system", "content": system_prompt}, 
        {"role": "user", "content": "What is the capital of India?"}
    ]
)

print(response.choices[0].message.content)