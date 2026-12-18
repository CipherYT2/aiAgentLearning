import ollama

usrInp = input("Task: ")


def addTask(task):
    with open("/Users/OL/agentProjects/aiAgentLearning/week15_personal_agent_v1/tasks.txt", 'a'):
        pass

    with open("/Users/OL/agentProjects/aiAgentLearning/week15_personal_agent_v1/tasks.txt", 'a') as file:
        file.write(task + ',false\n')

def listTasks():
    c = ''
    with open("/Users/OL/agentProjects/aiAgentLearning/week15_personal_agent_v1/tasks.txt", 'r') as file:
        i = 0
        for task in file:
            c = f'{i+1}. {task.split(',')[0]}'
            print(c)
            ttl += c
            i += 1

def removeTask():
    txtFile = "/Users/OL/agentProjects/aiAgentLearning/week15_personal_agent_v1/tasks.txt"
    
    with open(txtFile, "r") as file:
        tasks = file.readlines()

    listTasks()
    
    try:
        choice = int(input("\nChoose task number to remove: ")) - 1
    except ValueError:
        print("Please enter a valid number.")
        return

    if 0 <= choice < len(tasks):
        removed = tasks.pop(choice)
        with open(txtFile, "w") as file:
            file.writelines(tasks)
        print(f"Removed: {removed.strip()}")
    else:
        print("Invalid task number.")

def markTaskDone():
    with open("/Users/OL/agentProjects/aiAgentLearning/week15_personal_agent_v1/tasks.txt", 'a') as file:
        tasks = listTasks()
        try:
            doneTask = input("Input task number to mark done: ")
        except ValueError:
            print("Enter a valid number.")


        with open("/Users/OL/agentProjects/aiAgentLearning/week15_personal_agent_v1/tasks.txt", 'r') as rFile:
            ct = 1
            for i in rFile:
                keep = rFile.pop()
                ct += 1
            
        
                



stream = ollama.chat(
    model = 'gemma4:e2b',
    messages = [{
        'role': 'system',
        'content': f"Return 'add: ask', 'list tasks', 'remove: task', 'mark task done' or 'none' based on {usrInp} however, try to answer in the options other than 'none' unless absolutely necessary. Do NOT include any other text"
    }],
    stream = True
)
message = ''
for chunk in stream:
    message += str(chunk['message']['content'])
print(message)

if 'add: ' in message:
    addTask(message.split(':')[1].strip())

if 'list tasks' in message:
    listTasks()

if 'remove: ' in message:
    removeTask()

if 'mark ' in message:
    markTaskDone()

