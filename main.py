import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()

api_key = os.getenv("ANTHROPIC_API_KEY")
model = os.getenv("ANTHROPIC_MODEL")

client = Anthropic(api_key=api_key)

print(f"모델: {model}")
print(f"키 앞 10자: {api_key[:10]}")

count = 0

while True:
    user_input = input("You: ")

    if user_input.strip() == "":
        continue

    if user_input.strip() == "/exit" or user_input.strip() == "/quit":
        print(f"Bye! 총 {count}번 대화 했습니다.")
        break

    response = client.messages.create(
        model=model,
        max_tokens=1024,
        system="너는 간결하게 답하는 조수야.",
        messages=[
            {"role": "user", "content": user_input}
        ],
    )

    answer = ""
    for block in response.content:
        if block.type == "text":
            answer = block.text

    print(f"Claude: {answer}")
    count += 1