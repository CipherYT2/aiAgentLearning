import ollama

subject = input("What subject do you want to study: ")

stream = ollama.chat(
    model='gemma2', 
    messages=[{
        'role': 'system',
        'content': f"You are a professional mentor that helps people stude. Answer in strictly this format: Topic: explain the topic in a 1 short sentence\n\n QUIZ: 1. Question 1\n2. Question 2\n3. Question 3\n4. Question 4\n5. Question 5. Here is the subject/topic to study: {subject}"
    }],
    stream=True
)
print()
answer = ""
for chunk in stream:
    print(chunk['message']['content'], end='', flush=True)
    answer = answer + chunk['message']['content']
print(answer)
questionAns = input("Input your 5 answers seperated by a comma: ")

questAns1 ,questAns2, questAns3, questAns4, questAns5 = questionAns.strip().split(',')

stream = ollama.chat(
    model = 'gemma2',
    messages=[{
        'role': 'system',
        'content': f'The user answered 5 questions of a subject of {subject}. Give whether they are correct or wrong. Question 1 answer: {questAns1}, question2 answer {questAns2}, question 3 answer {questAns3}, question 4 answer {questAns4}, question 5 answer {questAns5}. Here is the questions that you asked and you will refer to NOTHING ELSE SHOULD BE ASSUMED: {answer}. THE FORMAT IS: Question 1: answer Why: explanation \nQuestion 2: answer Why: explanation... KEEP ON GIVING ANSWERS TO THE QUESTIONS UNTIL QUESTION 5'
    }]
    ,
    stream=True
)
print()
for chunk in stream:
    print(chunk['message']['content'], end='', flush=True)
