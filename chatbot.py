import os
from groq import Groq

# Load API key from environment
api_key = os.environ.get("GROQ_API_KEY")

if not api_key:
    print("ERROR: GROQ_API_KEY not found!")
    print("Run this in Terminal first:")
    print('export GROQ_API_KEY="your_key_here"')
    exit()

client = Groq(api_key=api_key)

print("\n✅ AI Chatbot is running!")
print("Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": user_input}
        ]
    )

    print("\nBot:", response.choices[0].message.content, "\n")
