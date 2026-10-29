def soru():
    client = OpenAI(api_key="none", base_url="http://localhost:11434/v1")
    while True:
        prompt = input("Ask orion> ")
        print("I'm Thinking...")
        response = client.chat.completions.create(
            model="erdem-agent",
            messages=[{"role": "user", "content": prompt}],
        )
        print(response.choices[0].message.content + "\nOrion is a AI and can make mistakes")