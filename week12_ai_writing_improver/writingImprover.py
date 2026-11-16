import ollama

text = input("Input the text: ")
style = input("1. Simple\n2. Formal\n3. Persuasive\n4. Friendly\n5. Concise\nInput number: ")

if style == '1':
    style = "simple. Don't use any confusing enlish"
elif style == '2':
    style = 'formal. Use formal english'
elif style == '3':
    style = 'persuasive. Make it more convincing'
elif style == '4':
    style = 'friendly. Make it as if you were talking to a friend.'
else:
    style = 'concise. Make it shorter'

stream = ollama.chat(
    model='gemma2',
    messages=[{
        'role': 'system',
        'content': f"Re-write the text provided into the style/tone of {style}. The text: {text}. ONLY PROVIDE THE TEXT DO NOT ADD ANY OTHER TEXT. Conform to english standards."
    }],
    stream=True
)
print()
for chunk in stream:
    print(chunk['message']['content'], end='', flush=True)
