import json
import requests
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key="https://random-word-api.herokuapp.com/word?number=10"

# word =["keep","humble","curiosity","optimal","efficient"]
check=0
new_words = []
# words from api key 
def new_words_from_openapi():
        openai_api_key = os.getenv("OPENAI_KEY")
        message=[
    {
        "role":"system",
        "content":"You are an English vocabulary teacher."
    },
    {
        "role":"user",
        "content":"""
    Give me 3 simple and 2 intermediate English words.
    Avoid rare, archaic, technical or highly specialized words.

    Return valid JSON in exactly this format:
    {
        "simple_words": ["word1", "word2", "word3"],
        "intermediate_words": ["word4", "word5"]
    }
    """
    }
]
        openai=OpenAI(api_key=openai_api_key)
        response2=openai.chat.completions.create(model="gpt-4o-mini",messages=message,response_format={"type":'json_object'})
        return json.loads(response2.choices[0].message.content)


def check_previousword():
   while len(new_words)<5:
    # response =requests.get(api_key)
    word =new_words_from_openapi()
    
    # print(word)
    # print(type(word))
    for w in word["simple_words"]:
        if w not in data and w not in new_words : # te word should not in data and shoulc not in new_words
            new_words.append(w)
            

    for v in word["intermediate_words"]:
        if v not in  data and v not in new_words:
            new_words.append(v)
   
           
   return new_words
# to get the meaning for the words 

def toget_meaning(word):
    openai_api_key = os.getenv("OPENAI_KEY")
    message=[{"role":"system","content":"you are an english vocabulary teacher.give short and simple answers.include only :\n1.Word\n2.Part of Speech\n3.Meaning in one simple sentence\n4.one example."
    "meaning ,part of speech and example"}
    ,
    {"role":"user","content":f"give meaning of the word : {word}"}]
    openai=OpenAI(api_key=openai_api_key)
    response1=openai.chat.completions.create(model="gpt-4o-mini",messages=message)
    return response1.choices[0].message.content
    # response1 = requests.get(url)
    # meaning_data = response1.json()
    # print(meaning_data)
    # if 'title' in meaning_data:
    #     print(" the meaning was not found")
    #     return
        
    # print(meaning_data[0]["meanings"][0]["definitions"][0]["definition"])
  
#to get the word 
def word_s(new_words):
    print(f"Todays word is'{new_words[check]}' !!!")
    print(toget_meaning(new_words[check]))
    sentence=input(f"Enter the sentence that have the '{new_words[check]}':")
    return sentence


# function to check grammer which users provide.
def check_grammar(sentence):
            openai_api_key = os.getenv("OPENAI_KEY")
            message=[
        {
            "role":"system",
            "content": "You are an English grammar teacher. Check the grammar of the given sentence. Correct any mistakes. If there are no mistakes, keep the original sentence unchanged. Explain mistakes in simple English and short . Return the result in valid JSON with the keys \n1.original_sentence, \n2.corrected_sentence, and\n 3.explanation."
        },
        {
            "role":"user",
            "content": f"Check the grammar of this sentence: {sentence}"
        }
    ]
            openai=OpenAI(api_key=openai_api_key)
            response3=openai.chat.completions.create(model="gpt-4o-mini",messages=message,response_format={"type":'json_object'})
            return json.loads(response3.choices[0].message.content)


# to check the word is there in sentence
def check_wordIn_sentence(new_words,user_sentence):
    
    while new_words not in user_sentence:
        user_sentence=input(f"Try again ! your sentence is wrong ,use '{new_words}'in your sentence :")
    result =check_grammar(user_sentence)
    print("Original Sentence:", result["original_sentence"])
    print("Corrected Sentence:", result["corrected_sentence"])
    print("Explanation:", result["explanation"])  
    user_sentence=input(f"enter the correct sentence using {new_words}:")
    # print(result)
    if check <len(new_words)-2:
        print("\n Now next word")
    return user_sentence
   
data={} # empty dict 

def to_store_words():
     data.update({new_words[check] :user_sentence} )
     with open("daily_words.json","w") as file: # file 
         json.dump(data,file)


#to get to know 
def to_know_learned_words():
   if os.path.exists("daily_words.json"): 
    with open("daily_words.json","r")as file:
        previous_words=json.load(file)
        data.update(previous_words)
        
        print("the word which we learned are :\n ")
        for i,(word,sentence) in enumerate(data.items(), start=1):
            print(f"{i}.{word}")
            print(f" Sentence :{sentence}") 
   else:
       print("No previously learned words found")   
# data.items() gives you both the word (key) and sentence (value).
# enumerate() adds numbering.

def load_progress():
    with open("progress.json","r")as file:
        progress_data=json.load(file)
        return progress_data


def save_progress(progress_data):
    with open("progress.json","w")as file:
        json.dump(progress_data,file) 


def initialize_progress():
    progress_data=load_progress()
    if not progress_data:
        progress_data ={
                "current_day":1,
                "days":{}
            }
        save_progress(progress_data)
    return progress_data   

def save_daily_words(progress_data,words):
   new_days={
        "words":words,
        "completed_words":[],
        "is_completed":False
    }
   days = progress_data["days"]
   day_key = str(progress_data["current_day"])
   days[day_key]=new_days
   save_progress(progress_data)

"""{
    "current_day": 1,
    "days": {
        "1": {
            "words": [
                "curious",
                "humble",
                "efficient",
                "optimal",
                "confident"
            ],
            "completed_words": [],
            "is_completed": false
        }
    }
} this is what i am storing  inside progressdata 
"""
def get_daily_words(progress_data):
    day_key=str(progress_data["current_day"])
    day=progress_data["days"]
    if day_key in day:
      current_dy=day[day_key]
      return current_dy["words"]
    else:
        return []
  #for end of day       
def end_ofday():
    bye= "\nThat is it for todays bye!! come tomorrow to do more 5 words"
    return bye




     
# main part of code
if __name__ =="__main__":
 to_know_learned_words()
 new_words= check_previousword()
 print("\n The words for todays are :")
 print(new_words)

 for check in range (5):
    user_sentence=word_s(new_words)
    user_sentence=check_wordIn_sentence(new_words[check],user_sentence) 
    # check_grammar(user_sentence) 
    to_store_words() 
   
    

 print(end_ofday())   





