from google import genai
import os 
from dotenv import load_dotenv
from google.genai import types
import json
from tools import get_current_time, create_file, delete_file
from pydantic import BaseModel

class Task(BaseModel):
    title: str
    priority: str
    steps: list[str]


load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

HISTORY_FILE ='chat_history.json' #specifying which json file to use for our history 


def load_history() -> list[dict]:
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, 'r') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []             #returns the history from the json file and loads it as a list of dicts
    return []                           #if file does not exist, return an empty list


def save_history(history: list[dict]):      
    with open(HISTORY_FILE, 'w') as f:
        json.dump(history, f, indent=2)     #save everything from our list to the json file
        


print("Loading history...")

history = load_history()                    #load our history from the json file into a history variable


print("History loaded, chatbot ready!")

if os.path.exists('tasks.json'):
    with open('tasks.json', 'r', encoding='utf-8') as f:             #loading our previous tasks from the tasks.json file into a list
        tasks = json.load(f)
else: 
    tasks = []

while True: 

    prompt = input("You: ")

    if prompt.lower().strip() == "exit":
        break 

    
    if prompt.startswith("/task"):
        result = client.models.generate_content(
            model = "gemini-3.5-flash-lite",
            contents = prompt.removeprefix("/task"),
            config = {"response_mime_type": "application/json", 
                      "response_schema": Task}

        )
        print(result.text)
        tasks.append(result.text)
        with open('tasks.json', 'w', encoding='utf-8') as f:            #rewriting tasks.json at every /task command
            json.dump(tasks, f, indent=4)

        continue

    history.append({"role": "user", "text": prompt})

    contents = [
            types.Content(role=m["role"], parts=[types.Part.from_text(text=m["text"])])
            for m in history   #give the history to Gemini in a structure it will understand
        ]
    

    print("Gemini: ", end="", flush=True)
    chat = client.chats.create(
        model="gemini-3.5-flash-lite",
        config= {"tools": [get_current_time, create_file, delete_file]},
        history=contents[-11:-1]
    )
    result = chat.send_message(prompt)
    
    response = result.text or "(EMPTY RESPONSE)"

    print(response)
    print()
    history.append({"role": "model", "text": response})
    save_history(history)


    
