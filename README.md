# RAGHAVA Bot — Retrieval-Augmented Q&A

RAGHAVA Bot is a question-answering project described in the profile portfolio as a chatbot using hybrid retrieval (keyword and vector search) with an agent workflow and Gemini-based generation.

## Intended workflow

1. Prepare and ingest the source documents.
2. Split documents into retrieval-friendly chunks.
3. Build keyword and vector representations.
4. Retrieve relevant passages for a user question.
5. Use the selected LLM to formulate an answer grounded in retrieved context.
6. Return the answer and, where implemented, its supporting sources.

Confirm exact filenames, configuration options, and the active model provider in the source before deploying.

## Technology

The project portfolio identifies Flask, Gemini, hybrid search, and agent workflows. Dependency versions and vector-store choices should be taken from the repository's actual dependency/configuration files.

## Setup

```bash
git clone https://github.com/parth656/RAGHAVA-BOT-Q-A.git
cd RAGHAVA-BOT-Q-A
```

Inspect the project files for the supported Python version, dependency file, and application entry point. Install the documented dependencies in a virtual environment, set required model-provider credentials through environment variables, and run the app using its configured entry point.

## Configuration and security

- Keep API keys in environment variables or deployment secrets.
- Never commit private documents, tokens, or local vector-store data.
- Document the required environment variable names in a sanitized `.env.example`.
- Avoid logging sensitive user prompts or retrieved private content.

## Evaluation

Evaluate retrieval and generation separately. Use a small set of questions with expected source documents, measure whether the right passages are retrieved, and review whether answers are supported by those passages. Test no-answer cases, irrelevant questions, and prompt-injection content in retrieved documents.

## Limitations

LLM answers can be incomplete or incorrect even when retrieval is relevant. Do not present generated responses as verified facts without checking their sources.

## Before release

- [ ] Add an architecture diagram and screenshots.
- [ ] Document exact install/run commands after checking the current files.
- [ ] Add example questions and expected source citations.
- [ ] Add tests for ingestion, retrieval, and error handling.
- [ ] Document data provenance and licensing.
