import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()

api_key = os.getenv("ANTHROPIC_API_KEY")
model = os.getenv("ANTHROPIC_MODEL")

client = Anthropic(api_key=api_key)

print(f"모델 : {model}")
print(f"키 앞 10자 : {api_key[:10]}")

count = 0

messages = []

while True:
    user_input = input("You :")

    if user_input.strip() =="":
        continue

    if user_input.strip()=="/exit" or user_input.strip()=="/quit":
        print(f"Bye! 총 {count}번 대화 하셨습니다." )
        break

    messages.append({"role" : "user" , "content" : user_input})

    response = client.messages.create(
        model=model,
        max_tokens=1024,
        system="너는 간결하게 대답하는 조수야",
        messages=messages,
    )

    answer=""
    for block in response.content:
        if block.type=="text":
            answer = block.text

    messages.append({"role" : "assistant" , "content" : answer})

    print(f"Claude : {answer}")
    count += 1


# TIL 2026-08-01 (Day 2)
GitHub doesn't accept passwords — I made a token. My username is gpyo94-cyber, not my display name.
- Rebuilt my chatbot from a blank file. Much less cheating than Day 1.
- print(model) at startup is a dashboard for developers, not a feature. I deleted it and the bot still worked.
- print(messages) showed me the warehouse growing in real time — every note needs the right role label.
- One-letter typos are fatal: 'assistent' got rejected by the server (BadRequestError), 'assistant' works.
- Python errors point at my code; server errors point at what I sent. !