from mistralai import Mistral

api_key = "fDaMTnm5IOIohegyDcoJViBShXEgw6CG"

client = Mistral(api_key=api_key)

while True:
    user_input = input("You: ")

    response = client.chat.complete(
        model="mistral-small",
        messages=[
            {"role": "user", "content": user_input}
        ]
    )

    print("Bot:", response.choices[0].message.content)