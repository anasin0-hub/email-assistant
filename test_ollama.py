import ollama

response = ollama.chat(
    model='llama3.2:3b',
    messages=[{'role': 'user', 'content': 'what is 2 + 2'}]
)

print(response['message']['content'])
