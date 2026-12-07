from openai import OpenAI
import time
def welcome():
    print("     HELLO WELCOME TO ORION")
def soru():


    client = OpenAI(
        base_url="http://localhost:11434/v1",
        api_key="ollama"
    )
    prompt = input("Ask orion> ")
    print("modele bağlandı")
    print("I'm Thinking...")
    pno=1
    prompts=[{}]
    pno+=1
    
    response = client.chat.completions.create(
        model="erdem-agent",
        messages=[
            {"role": "user", "content": f"{prompts} sohbet geçmişini baz alarak cevapla : {prompt}"}
        ],
    )
    prompts.append({int(pno):prompt})


    print(response.choices[0].message.content+"\n\nOrion is a AI and can make mistakes")

while True:
    welcome()
    soru()
