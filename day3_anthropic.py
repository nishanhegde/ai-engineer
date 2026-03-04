import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from env

# DIFFERENCE 1: System prompt placement
# OpenAI — system prompt is a message with role='system' inside the messages list:
#   client.chat.completions.create(messages=[{"role": "system", "content": "You are..."}, ...])
#
# Anthropic — system prompt is a separate top-level parameter, NOT inside messages:
#   client.messages.create(system="You are...", messages=[...])

# DIFFERENCE 2: Response access
# OpenAI:   response.choices[0].message.content
# Anthropic: message.content[0].text

# DIFFERENCE 3: max_tokens
# OpenAI — optional (has a default)
# Anthropic — REQUIRED, must always be set explicitly

message = client.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=1024,                          # required in Anthropic, optional in OpenAI
    system="You are a helpful assistant.",    # top-level param (not inside messages)
    messages=[{"role": "user", "content": "Say hello in one sentence"}]
)

print(message.content[0].text)  # Anthropic: message.content[0].text
                                 # OpenAI:    response.choices[0].message.content
