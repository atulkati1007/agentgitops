import os
from dotenv import load_dotenv, find_dotenv

_ = load_dotenv(find_dotenv(),override=True)

GROQ_API_KEY = os.getenv('GROQ_API_KEY')
#GROQ_PROJECT_ID = os.getenv('GROQ_PROJECT_ID')
MODEL_NAME = os.getenv("GROQ_MODEL_NAME")

print(GROQ_API_KEY)
#print(GROQ_PROJECT_ID)
print(MODEL_NAME)