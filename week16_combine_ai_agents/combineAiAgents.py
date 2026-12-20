import ollama
import sys

def researchAgent():
    with open('/Users/OL/agentProjects/aiAgentLearning/week14_improved_research_agent/improveResearchAgent.py', 'r') as file:
        exec(file.read())

def taskAgent():
    with open('/Users/OL/agentProjects/aiAgentLearning/week15_personal_agent_v1/personalAgentV1.py', 'r') as file:
        exec(file.read())


stream = ollama.chat(
    model = 'gemma4:e2b',
    messages = [{
        'role': 'system',
        'content': f"Decide whether the user is trying to research a topic or edit their tasklist. Return 'research' if they are trying to research, and 'task' if they are trying to edit a task. Do NOT include any other text."
    }],
    stream = True
)
message = ''
for chunk in stream:
    message += str(chunk['message']['content'])

if message.strip() == 'research':
    researchAgent()
else:
    taskAgent()



request = str(input("Input thy's purpose: "))

stream = ollama.chat(
    model = 'gemma4:e2b',
    messages = [{
        'role': 'system',
        'content': f"Decide whether the user is trying to research a topic or edit their tasklist. Here is the input: {request}. Return 'research' if they are trying to research, and 'task' if they are trying to edit a task, with NO extra text even if they ask about the topic. Another agent will handle that."
    }],
    stream = True
)
message = ''
for chunk in stream:
    message += str(chunk['message']['content'])

print(message)

if message.strip() == 'research':
    researchAgent()
if message.strip() == 'task':
    taskAgent()
