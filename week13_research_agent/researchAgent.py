from ddgs import DDGS
import ollama


topic = input("Topic to research on: ")

formatedResults = []


results = DDGS().text(topic, max_results=5)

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
        'content': f"You are a AI research assistant. Generate a short useful summary based on these research topics: topic: {topic}, search results: {formatedResults}"
    }],
    stream=True
)
print()
for chunk in stream:
    print(chunk['message']['content'], end='', flush=True)
