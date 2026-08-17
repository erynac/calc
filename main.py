import requests

prompt = """You're a calculator. Just get straight to the equation. Don't output the expression before the equals sign.
User input:"""
while True:
    user_input = input(">>> ")
    if user_input == "bye bye":
        break
    response = requests.post(
        "http://localhost:11434/api/chat",
        json={
            "model": "qwen3:4b",
            "messages": [
                {"role": "user", "content": f"{prompt} {user_input}"}
            ],
            "stream": False
        }
    )

    answer = response.json()["message"]["content"]

    print(answer)