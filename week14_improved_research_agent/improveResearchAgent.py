from ddgs import DDGS
import ollama
import sys


topic = input("Topic to research on: ")

formatedResults = []

try:
    results = DDGS().text(topic, max_results=5)
except Exception as e:
    results = []
    print("No results found.")


for i in range(5):
    try:
        formatedResults.append(f"{i + 1}. {results[i]['title']}, \n{results[i]['body']}\n")
    except IndexError:
        break
formatedResults = ''.join(formatedResults)

stream = ollama.chat(
    model='gemma2',
    messages=[{
        'role': 'system',
        'content': f"You are a AI research assistant. Generate a short useful summary based on these research topic:  {topic}, search results: {formatedResults} If the topic is unclear ask 1-2 questions and if there is a question always end with a ?. Do NOT end the responsee in a ? if the topic is clear enough. Do NOT guess what the user is saying. If you are not sure, ask to input clearer again."
    }],
    stream=True
)
print()
response = ""
for chunk in stream:
    print(chunk['message']['content'], end='', flush=True)
    response += chunk['message']['content']

if response.strip().endswith('?'):
    running = True
    while running:
        topic = input("Re-input your topic in a clearer way: ")
        ollama.chat(
            model='gemma2',
            messages=[{
                'role': 'system',
                'content': 'Return the word True if the topic is enough to research about after web search or False if not.'
            }],
            stream=True
        )
    for chunk in stream:
        if chunk['message']['content'] == 'True':
            running = False
        else:
            continue
try:
    results = DDGS().text(topic, max_results = 5)
except Exception as e:
    pass

for i in range(5):
    try:
        formatedResults.append(f"{i + 1}. {results[i]['title']}, \n{results[i]['body']}\n")
    except IndexError:
        break
formatedResults = ''.join(formatedResults)

stream = ollama.chat(
    model = 'gemma2',
    messages = [{
        'role': 'system',
        'content': f'You are a proffessional researcher, and here is the updated topic to research about: {topic}, and here are the search results: {formatedResults}.'
    }]
)
