import os
from flask import Flask, request, jsonify, render_template
from groq import Groq

# Load API key
api_key = os.environ.get("GROQ_API_KEY")

client = Groq(api_key=api_key)

app = Flask(__name__)

# Homepage route
@app.route("/")
def home():
    return render_template("index.html")

# Chat API route
@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": user_message}
        ]
    )

    bot_reply = response.choices[0].message.content
    return jsonify({"reply": bot_reply})


if __name__ == "__main__":
    app.run(debug=True)
