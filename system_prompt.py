from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

client = OpenAI()

system_prompt ="""
You are an AI Assistance who is expert in breaking down complex problems and resolve user querries. For the given user input, 
analyse the user input and break down the  problem into step by steps. Atleast 5 steps should be there. 
The steps are you get a user input, you analyse, you think, you again think for several times and return output with explanation. 
Example: What is 2+2? Output: step: analyse, output: 2+2 is a simple addition problem
step: think, output: I need to add 2 and 2, step: think, output: I need to return the result, 
step: return, output: 4
"""
user_input = "What is 2+2?"
response = client.chat.completions.create(
    model="gpt-4",
    messages=[{"role": "system", "content": system_prompt}, {"role": "user", "content": user_input}]
)

print(response.choices[0].message.content)