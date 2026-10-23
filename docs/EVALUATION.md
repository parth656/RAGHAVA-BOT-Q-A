# RAGHAVA Bot Evaluation Plan

This plan is intended for a retrieval-augmented question-answering system. Adapt the test commands to the current implementation.

## Test set

Create a small, versioned set of questions with:
- Expected source document(s)
- Key facts expected in the answer
- Whether the corpus contains enough information to answer
- Known tricky or ambiguous phrasing

Do not use confidential documents in public fixtures.

## Measure retrieval and generation separately

**Retrieval checks**
- Was at least one relevant source retrieved?
- Were the most useful passages ranked near the top?
- Did metadata filters behave as expected?

**Answer checks**
- Are claims supported by retrieved passages?
- Does the assistant abstain when evidence is missing?
- Are citations or source links correct where implemented?
- Does the answer remain useful when documents conflict?

## Failure cases

Test empty indexes, malformed documents, irrelevant questions, model timeouts, rate limits, duplicate chunks, and prompt-injection text inside documents.

## Reporting

Record the model/provider, embedding model, chunking settings, top-k, dataset version, test date, and evaluation method. Do not report a score without describing the dataset and metric.
