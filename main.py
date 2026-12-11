from openai import OpenAI
from openai import OpenAI, APIConnectionError
import time

gecmis = []  
commands=["/clear", "/exit"]
def welcome():
    print("     HELLO WELCOME TO ORION")
    print("     type /clear to clear chat memory and /exit to exit app")
def soru():


    client = OpenAI(
        base_url="http://localhost:11434/v1",
        api_key="ollama"
    )
    prompt = input("Ask orion> ")

    komut = prompt.strip().lower()

    if komut.startswith("/"):
        if komut == "/clear":
            gecmis.clear()
            print("Chat memory cleared.")
        elif komut == "/exit":
            print("Goodbye 👋")
            raise SystemExit
        else:
            print(f"Command not found. These are the commands you can use: {commands}")

    



    else:
        try:


            gecmis.append({"role": "user", "content": prompt})

            response = client.chat.completions.create(
                model="orion-agent",
                messages=gecmis[-20:],
            )
            print("Connected to the model")
            print("I'm Thinking...")
            cevap = response.choices[0].message.content
            gecmis.append({"role": "assistant", "content": cevap})


            print(cevap+"\n\nOrion is a AI and can make mistakes\n\n")
        except APIConnectionError:
            print("Couldn't connect to the server. Try cheking the server is active or not")




welcome()
while True:

    soru()

    
