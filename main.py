from openai import OpenAI
import time
def welcome():
    print("     HELLO WELCOME TO ORION")
def soru():


    client = OpenAI(
        base_url="http://192.168.1.30:11434/v1",
        api_key="ollama"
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
