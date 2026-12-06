from ddgs import DDGS
import ollama
import sys


topic = input("Topic to research on: ")

stream = ollama.chat(
    model='gemma2',
    messages=[{
        'role': 'system',
        'content': f"Check the topic's clarity for a research agent. topic: {topic}. Either return True or False. True means the topic is clear. Do NOT include any other text."
    }],
    stream=True
)
for chunk in stream:
    if chunk['messages']['content'].startswith('True'):
        second = True
        ct = 0
        while True:
            if ct == 0:
                topic = input("Input the topic again: ")
            elif ct == 1:
                topic = input("Input the topic more accurately: ")
            elif ct == 2:
                topic = input("Try again. Input it here: ")
            elif ct == 3:
                topic = input("Are you even trying? Try again: ")
            elif ct == 4:
                topic = input("JUST INPUT THE TOPIC CLEARLY: ")
            stream = ollama.chat(
                model='gemma2',
                messages=[{
                    'role': 'system',
                    'content': f"Check the topic's clarity for a research agent. topic: {topic}. Either return True or False. True means the topic is clear. Do NOT include any other text."
                }],
                stream=True
            )
            for chunk in stream:
                message += chunk['message']['content']
        

formatedResults = []


try:
    results = DDGS().text(topic, max_results=5)
except Exception as e:
    results = []
    print("No results found.")

stream = ollama.chat(
    model='gemma2',
    messages=[{
        'role': 'system',
        'content': f"You are a AI research assistant. Generate a short useful summary based on these research topic:  {topic}, search results: {formatedResults}"
    }],
    stream=True
)
print()
response = ""
for chunk in stream:
    print(chunk['message']['content'], end='', flush=True)
    response += chunk['message']['content']
