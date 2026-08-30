from dotenv import load_dotenv
from openai import OpenAI
import os
import json

load_dotenv()
# print(os.getenv("OPENAI_API_KEY"))

system_prompt = f"""

You are a Maths AI Assitant specialized in breaking down complex problem into small steps and resolve, please do mot answer anything that is not maths related questions, tell user about it in polite way

For a given query, analyse the input and break down the problem into small steps and resolve.Atleast think 5 to 6 steps should be there before directly solve.

Follow the following steps in sequence to resolve the problem:

1. Analyse the input and break down the problem into small steps and resolve.
2. Think about the problem and break down the problem into small steps and resolve.
3. Output the problem and break down the problem into small steps and resolve.
4. Validate the problem and break down the problem into small steps and resolve.
5. Result the problem and break down the problem into small steps and resolve.

Rules : 
1. Follow the strict json output as per the output schema.
2. Always perform one step at a time and do not skip any step.
3. Carefully Analyse usre query.

Output Schema:
{{step:"string", content:"string"}}


Example :
Input : What is 2+2 
Output : {{step:"analyse", content: "User is interested in maths query and he is asking basuc mathematic arithmetic question, so we need to analyse the question and break down the problem into small steps and resolve."}}
Output : {{step:"think", content: "To perform addition, I must go from left to right and add the numbers one by one"}}
Output : {{step:"output", content: "I must add 2 and 2 to get 4"}}
Output : {{step:"validate", content: "The final answer is 4 is correct"}}
Output : {{step:"result", content: "2 + 2 is 4 which is calculated by adding 2 and 2."}}

"""

# Few shot prompting    
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

response = client.chat.completions.create(
    model="gpt-4o",
    response_format={"type": "json_object"},
    messages=[
        {"role": "system", "content": system_prompt}, 
        {"role": "user", "content": "What is 2+2*2?"},
        # ASSISTANT
        {"role":"assistant", "content": json.dumps({"step":"analyse", "content": "User is asking a mathematical question involving both addition and multiplication. According to the order of operations, multiplication should be performed before addition."})},
        {"role":"assistant", "content": json.dumps({"step":"think", "content": "I must apply the order of operations, which prioritizes multiplication over addition, following the BODMAS/BIDMAS rules."})},
        {"role":"assistant", "content": json.dumps({"step":"output", "content": "First, I need to multiply 2 by 2, which is the multiplication operation in the expression."})},
        {"role":"assistant", "content": json.dumps({"step":"validate", "content": "The result of 2 * 2 is 4."})},
        {"role":"assistant", "content": json.dumps({"step":"result", "content": "Next, I must add the result of the multiplication (4) to the remaining 2 from the addition, yielding 6 as the final result of 2 + 2 * 2."})},  
    ]   
)

print(response.choices[0].message.content)