import json
import re
import sys
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))

from generation.gemini_generation import main
from tools import pdfcreator, textfilecreator, send_email


class AgentRunner:
    def __init__(self, logs_path="logs.json"):
        self.logs_path = logs_path
        self.cache = {}

        try:
            with open(self.logs_path, "r", encoding="utf-8") as f:
                self.tools_info = json.load(f)
        except FileNotFoundError:
            self.tools_info = {}

    def detect_action(self, user_query):
        query = user_query.lower()

        wants_pdf = any(word in query for word in [
            "pdf",
            "make pdf",
            "create pdf",
            "convert to pdf",
            "download pdf"
        ])

        wants_text = any(word in query for word in [
            "text file",
            "txt",
            "txt file",
            "save as text"
        ])

        wants_email = any(word in query for word in [
            "email",
            "mail",
            "send email",
            "send mail"
        ])

        if wants_pdf and wants_text and wants_email:
            return "all"

        if "all" in query and any(word in query for word in ["pdf", "text", "email", "mail"]):
            return "all"

        if wants_pdf:
            return "pdf"

        if wants_text:
            return "text"

        if wants_email:
            return "email"

        return "answer"

    def clean_user_query(self, user_query):
        query = user_query

        remove_words = [
            "make pdf",
            "create pdf",
            "convert to pdf",
            "download pdf",
            "pdf",
            "make text file",
            "text file",
            "txt file",
            "txt",
            "save as text",
            "send email",
            "send mail",
            "email",
            "mail",
            "send it",
            "export",
            "download",
            "all"
        ]

        for word in remove_words:
            query = re.sub(word, "", query, flags=re.IGNORECASE)

        return query.strip()

    def understand_question(self, user_query):
        prompt = f"""
You are an intent understanding agent.

User query:
{user_query}

Identify what the user wants in one short sentence.
Do not answer the question.
Only explain the intent.
"""

        intent = main(prompt)

        self.cache["intent_understanding"] = {
            "input": user_query,
            "output": intent,
            "time": str(datetime.now())
        }

        return intent

    def generate_answer(self, user_query, context=None):
        if context:
            prompt = f"""
You are a helpful AI assistant for Raghava Real Estate.

Answer the user's question using only the given context.

Context:
{context}

Question:
{user_query}

Answer:
"""
        else:
            prompt = f"""
You are a helpful AI assistant.

Answer the user's question clearly.

Question:
{user_query}

Answer:
"""

        response = main(prompt)

        self.cache["response_generation"] = {
            "input": user_query,
            "context": context,
            "output": response,
            "time": str(datetime.now())
        }

        return response

    def execute_tool(self, action, content, receiver_email=None):
        result = {}

        if action == "pdf":
            pdf_file = pdfcreator(content)
            result["pdf_file"] = pdf_file

        elif action == "text":
            text_file = textfilecreator(content)
            result["text_file"] = text_file

        elif action == "email":
            send_email(content, receiver_email=receiver_email)
            result["email"] = "sent"
            result["receiver_email"] = receiver_email

        elif action == "all":
            pdf_file = pdfcreator(content)
            text_file = textfilecreator(content)
            send_email(content, receiver_email=receiver_email)

            result["pdf_file"] = pdf_file
            result["text_file"] = text_file
            result["email"] = "sent"
            result["receiver_email"] = receiver_email

        self.cache["tool_execution"] = {
            "action": action,
            "result": result,
            "time": str(datetime.now())
        }

        return result

    def run(self, user_query, context=None, receiver_email=None):
        self.cache = {}

        action = self.detect_action(user_query)
        clean_query = self.clean_user_query(user_query)

        if not clean_query:
            clean_query = user_query

        intent = self.understand_question(user_query)

        response = self.generate_answer(
            user_query=clean_query,
            context=context
        )

        tool_result = {}

        if action != "answer":
            tool_result = self.execute_tool(
                action=action,
                content=response,
                receiver_email=receiver_email
            )

        final_output = {
            "original_query": user_query,
            "clean_query": clean_query,
            "detected_action": action,
            "intent": intent,
            "response": response,
            "tool_result": tool_result,
            "cache": self.cache
        }

        return final_output


if __name__ == "__main__":
    runner = AgentRunner()
    query = input("Enter query: ")
    result = runner.run(query)
    print(json.dumps(result, indent=4))