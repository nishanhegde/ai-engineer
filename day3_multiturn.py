import anthropic

client = anthropic.Anthropic()

messages = []  # no system message inside the list for Anthropic

print("Chat with Claude (type 'quit' to exit)\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break

    messages.append({"role": "user", "content": user_input})

    response = client.messages.create(
        model="claude-sonnet-4-5",
        system="You are a helpful assistant.",
        messages=messages,
        max_tokens=512
    )

    reply = response.content[0].text
    messages.append({"role": "assistant", "content": reply})

    print(f"Claude: {reply}\n")
