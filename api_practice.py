# requests.get() sends a GET request to a URL.
#.status_code tells us whether the request was successful.

""" For example:
- 200 → Successful request.
- 404 → Resource not found.
- 500 → Server error."""
# response.json() → Gets JSON data directly from an API response.

import requests
# api_key="https://random-word-api.herokuapp.com/word?number=5"
# response =requests.get(api_key)
# word =response.json()
# print(response.status_code) 
# print(word)
# print(type(word))
import json
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# url = "https://api.dictionaryapi.dev/api/v2/entries/en/curiosity"

# response = requests.get(url)
# meaning_data = response.json()

# print(meaning_data)
# print("================")
# print(meaning_data[0].keys())
# print("================")
# print(meaning_data[0]["meanings"])
# print(meaning_data[0]["meanings"][0].keys())
# print(meaning_data[0]["meanings"][0]["definitions"][0]["definition"])

def toget_meaning(word):
    openai_api_key = os.getenv("OPENAI_KEY")
    message=[{"role":"system","content":"you are an english vocabulary teacher that provide"
    "meaning ,part of speech and example"},
    {"role":"user","content":f"give meaing on this {word}"}]
    openai=OpenAI(api_key=openai_api_key)
    response1=openai.chat.completions.create(model="gpt-4o-mini",messages=message)
    return response1.choices[0].message.content
def new_words_from_openapi():
        openai_api_key = os.getenv("OPENAI_KEY")
        message=[
    {
        "role":"system",
        "content":"You are an English vocabulary teacher."
    },
    {
        "role":"user",
        "content":"Give me 3 simple and 2 intermediate English words,no rare,archaic"
        ",technical or highly specialized words,return only valid json "
    }
]
        openai=OpenAI(api_key=openai_api_key)
        response2=openai.chat.completions.create(model="gpt-4o-mini",messages=message,response_format={"type":'json_object'},timeout=60.0)
        return json.loads(response2.choices[0].message.content)

def check_grammar(sentence):
            openai_api_key = os.getenv("OPENAI_KEY")
            message=[
        {
            "role":"system",
            "content":"You are an English vocabulary teacher,which checks the grammer of the user sentence .include \n Your Sentence :\n.Corrected Sentence.\nExplanation."
        },
        {
            "role":"user",
            "content":"you will check the user sentence and if the sentence has any grammmar mistake then tell the mistake and always asked to correct  "
        }
    ]
            openai=OpenAI(api_key=openai_api_key)
            response3=openai.chat.completions.create(model="gpt-4o-mini",messages=message,response_format={"type":'json_object'})
            return json.loads(response3.choices[0].message.content)



def test_funct():
    word=new_words_from_openapi()
    print(word)
    print(word["simple_words"])
    print(word["intermediate_words"])
# name ="curiosity"
# name1=toget_meaning(name)
# print(name1)
test_funct()