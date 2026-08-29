from google import genai
from google.genai import types
from dotenv import load_dotenv
import os
load_dotenv()

client = genai.Client(API_KEY="crsr_2bbfdaa5ec4d766330bb36650f8779e8f8b5086e2b4a5054fdc2ec4026cac6e8")
# change the API KEY

response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents="Hello"
)

print(response.text)