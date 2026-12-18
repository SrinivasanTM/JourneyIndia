import joblib 
from openai import OpenAI 
import pandas as pd
from dotenv import load_dotenv
from main import recommendatation
import os
import joblib
print(recommendatation, type(recommendatation))
print(len(recommendatation))
try:
    model = joblib.load("model.pkl")
    print("Model loaded successfully")
except Exception as e: 
    print("Something fishy model not loaded", e)

load_dotenv()
print(load_dotenv())
try:
    api_key = os.getenv("api_key","lm-studio")
    print("API key fetched successfully")
except Exception as e :
    print("API is not found or something is not working properly ", e)

try:
    cilent = OpenAI(
        base_url = "http://127.0.0.1:1234/V1",
        api_key = api_key,
        timeout = 300,
        max_retries = 3
    )
    print("Connected with the local LLM model")
except Exception as e :
    print("Check the connection URL", e)

def generate_response(suggestetd_place):
    sys_mes = "you are a agent and you need to describe the place in three bullest points"

    prompt = f'''
    Read the place form the list {suggestetd_place}
    Instruction : 
    Go through the entire list 
    Give answer for the each question
    Dont give the answer in single para 
    Dont skip or omit any items
    '''

    # Generate response
    try:
        response = cilent.chat.completions.create(
            model="local-model",
            messages=[
            {"role": "system", "content": sys_mes},
            {"role" : "user", "content" : prompt}
            ],
            temperature=0
        )
        print("Working fine ")
    except Exception as e : 
        print("Some thing went wrong", e)

    print("\n", "LLM Responses")
    print(response.choices[0].message.content)
    return(response.choices[0].message.content)





