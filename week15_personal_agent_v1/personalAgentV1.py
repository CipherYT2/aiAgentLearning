import ollama

usrInp = input("Task: ")


def addTask(task):
    with open("/Users/OL/agentProjects/aiAgentLearning/week15_personal_agent_v1/tasks.txt", 'a'):
        pass

    with open("/Users/OL/agentProjects/aiAgentLearning/week15_personal_agent_v1/tasks.txt", 'a') as file:
        file.write(task + ',false')

def listTasks():
    with open("/Users/OL/agentProjects/aiAgentLearning/week15_personal_agent_v1/tasks.txt", 'r') as file:
        i = 0
        for task in file:
            print(f'{i+1}. {task.split(',')[0]}')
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

def markTaskDone(currentTask):
    with open("/Users/OL/agentProjects/aiAgentLearning/week15_personal_agent_v1/tasks.txt", 'a') as file:
        listTasks()
        try:
            doneTask = input("Input task number to mark done: ")
        except ValueError:
            print("Enter a valid number.")


        with open("/Users/OL/agentProjects/aiAgentLearning/week15_personal_agent_v1/tasks.txt", 'r') as rFile:
            for task in rFile:
                if task == doneTask:
                    file.write(task + ',true')
                else:
                    file.write(task + ',false')
        
                



stream = ollama.chat(
    model = 'gemma4:e2b',
    messages = [{
        'role': 'system',
        'content': f"Return 'add: ask', 'list tasks', 'remove: task', 'mark |task| done' or 'none' based on {usrInp}. Do NOT include any other text"
    }],
    stream = True
)
message = ''
for chunk in stream:
    message += chunk['message']['content']

if 'add: ' in message:
    addTask(message.split(':').strip()[1])

if 'list tasks' in message:
    listTasks()

if 'remove: ' in message:
    removeTask()

if 'mark: ' in message:
    markTaskDone(message.split('|')[1])

