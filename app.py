from flask import Flask, render_template, request, jsonify

from src.vectorizer import Vectorize
from src.retriever import retrieve
from generation.ollama_generation import generate_response


app = Flask(__name__)

vt = Vectorize()
vector = vt.dense_vector()

rt = retrieve()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    query = request.form.get("query", "").strip()

    if not query:
        return jsonify({
            "query": "",
            "response": "Please enter a question."
        }), 400

    context = rt.top_k(query, vector, 5)

    prompt = f"""
You are a senior AI assistant for Raghava Real Estate.

Answer the user's question using only the provided context.

Context:
{context}

Question:
{query}

Answer:
"""

    response = generate_response(prompt)

    return jsonify({
        "query": query,
        "response": response
    })


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)