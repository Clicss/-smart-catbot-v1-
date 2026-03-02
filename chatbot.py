import random
import json
from datetime import datetime
print("===Smart Catbot v1.0 ===")
name = input("what's your name? ")
print("hi,", name, "!")
print("I'm your assistant. Ask me anything!")
def get_joke():
    jokes = [
    "Hello, technical support? — Yes. — The keyboard isn't working. — Press any button. — Which one?",
    "Why didn't the programmer go outside? — There was no Wi-Fi.",
    "I'm not lazy; I'm in power-saving mode.",
    "How many programmers does it take to change a light bulb? — None, it's a hardware problem",
    "Why is Python in a hurry? — He knows that the key is to interpret things correctly",
    "Bytes don't go to bars; they're always in bits",
    "What does Java C++ say? — You're so cool!",
    "Why didn't the ML model pass the interview - Overtrained."
    
    ]
    return random.choice(jokes)
def show_stats(data):
    print("--- Your Stats ---")
    print(f"Jokes: {data['jokes']}")
    print(f"Time: {data['time']}")
    print(f"Help: {data['help']}")
    print("------------------")
def get_current_time():
    now = datetime.now()
    time__string = now.strftime("%H:%M")
    return time__string
def save_stats(data):
    with open ("stats.json", "w") as f:
        json.dump(data, f, indent=4)
    print("Stats saved to stats.json")
try:
    with open("stats.json", "r") as f:
        stats = json.load(f)
    print("Stats loaded from file.")
except:
    stats = {
    "jokes": 0,
    "time": 0,
    "help": 0,
    }
    print("New stats creared.")
while True:
    question = input("What do you want to do? ").strip()
    if question == "exit": 
        print("Bye,", name, "!")
        save_stats(stats)
        break
    if question == "help":
        stats["help"] = stats["help"] + 1
        print("I can help: please, help")
    elif question == "about":
        print("I am a version v1.0, bot created by the owner!")
    elif question == "time":
        print("current time:", get_current_time())
        stats["time"] = stats["time"] + 1
        print(f"Time requested: {stats['time']}")
    elif question == "name":
        print("Your name is", name)
    elif question == "joke":
        print(get_joke())
        stats["jokes"] = stats["jokes"] + 1
        print(f"jokes requested: {stats['jokes']}")
    elif question == "stats":
        show_stats(stats)
    else:
        print("I'm not trained for this topic yet...")
        print("Try: help, about, time, name")