import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()

api_key = os.getenv("ANTHROPIC_API_KEY")
model = os.getenv("ANTHROPIC_MODEL")

client = Anthropic(api_key=api_key)

print(f"모델: {model}")
print(f"키 앞 10자:{api_key[:10]}")

count=0

messages=[]

while True:
    user_input = input("You:")

    if user_input.strip()=="":
        continue

    if user_input.strip()=="/exit" or user_input.strip()=="/quit":
        print(f"Bye! 총{count}번 대화 하셨습니다.")
        break

    messages.append({"role" : "user", "content" : user_input})

    response = client.messages.create(
        model=model,
        max_tokens=1024,
        system="너는 간결하게 대답하는 조수야.",
        messages=messages,
    )

    answer =""
    for block in response.content:
        if block.type == "text":
            answer = block.text

    messages.append({"role" : "user" , "content" : answer})

    print(f"Claud: {answer}" )
    count +=1

