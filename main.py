from openai import OpenAI
import time
def welcome():
    print("     HELLO WELCOME TO ORION")
def soru():
    client = OpenAI(
        api_key="none",
        base_url="http://localhost:11434/v1",
    )
    prompt = input("Ask orion> ")
    print("modele bağlandı")
    print("I'm Thinking...")

    response = client.chat.completions.create(
        model="erdem-agent",
        messages=[
            {"role": "user", "content": prompt}
        ],
    )

    print(response.choices[0].message.content+"\nOrion is a AI and can make mistakes")

    return soru()
welcome()
soru()