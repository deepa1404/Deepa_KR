import ollama
messages = [{
    "role": "system",
    "content":"you are my best friend. "
}
]
while True:
    user_input = input("You: ")
    if user_input == "bye":
        print("Bot: Goodbye! It was nice talking to you.")
        break
    messages.append({"role": "user", "content": user_input})
    
    response = ollama.chat(
        model='llama3.2',
        messages=messages
    )
    
    bot_response = response['message']['content']
    print(f"Bot: {bot_response}")
    
    messages.append({"role": "assistant", "content": bot_response})