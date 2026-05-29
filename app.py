from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

import os
API_KEY = os.environ.get("GEMINI_API_KEY")
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.json
    question = data.get("question")
    subject = data.get("subject")
    prompt = f"You are an expert engineering tutor. Subject: {subject}. Answer this clearly: {question}"
    response = model.generate_content(prompt)
    return jsonify({"answer": response.text})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)