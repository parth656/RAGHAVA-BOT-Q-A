from flask import Flask, render_template, request, jsonify

from src.vectorizer import Vectorize
from src.retriever import retrieve
from generation.gemini_generation import main
from agent.agents_runner import AgentRunner


app = Flask(__name__)

vt = Vectorize()
vector = vt.dense_vector()

rt = retrieve()
agent = AgentRunner()


def should_call_agent(query):
    query = query.lower()

    keywords = [
        "pdf",
        "make pdf",
        "create pdf",
        "convert to pdf",
        "download pdf",
        "text file",
        "txt",
        "txt file",
        "save as text",
        "email",
        "mail",
        "send email",
        "send mail",
        "export",
        "download",
        "save"
    ]

    return any(keyword in query for keyword in keywords)


def wants_email(query):
    query = query.lower()

    keywords = [
        "email",
        "mail",
        "send email",
        "send mail"
    ]

    return any(keyword in query for keyword in keywords)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    query = request.form.get("query", "").strip()
    receiver_email = request.form.get("receiver_email", "").strip()

    if not query:
        return jsonify({
            "success": False,
            "response": "Please enter a question."
        }), 400

    if wants_email(query) and not receiver_email:
        return jsonify({
            "success": False,
            "need_receiver_email": True,
            "query": query,
            "response": "Please enter receiver email address before sending the email."
        }), 200

    context = rt.top_k(query, vector, 5)

    if should_call_agent(query):
        try:
            result = agent.run(
                user_query=query,
                context=context,
                receiver_email=receiver_email
            )

            return jsonify({
                "success": True,
                "agent_used": True,
                "query": query,
                "response": result.get("response", ""),
                "tool_result": result.get("tool_result", {}),
                "full_result": result
            })

        except Exception as e:
            return jsonify({
                "success": False,
                "agent_used": True,
                "query": query,
                "response": f"Error while executing tool: {str(e)}"
            }), 500

    prompt = f"""
You are a senior AI assistant for Raghava Real Estate.

Answer the user's question using only the provided context.

Context:
{context}

Question:
{query}

Answer:
"""

    try:
        response = main(prompt)

        return jsonify({
            "success": True,
            "agent_used": False,
            "query": query,
            "response": response
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "agent_used": False,
            "query": query,
            "response": f"Error while generating response: {str(e)}"
        }), 500


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)