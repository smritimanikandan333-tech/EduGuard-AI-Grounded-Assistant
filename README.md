
# EduGuard AI – Grounded Educational Assistant

## About
EduGuard AI is a grounded educational assistant.
It answers questions using a predefined educational knowledge base.

## Features
- Educational question answering
- Unsafe request detection
- Off-topic request filtering
- Knowledge-based responses
- Automated evaluation and scoring
- Estimated token usage tracking

## Technologies Used
- Python
- Pandas
- JSON
- Google Colab

## Project Structure
EduGuard_AI/
    app.py
    knowledge_base/
        knowledge.txt
    evaluation/
    results/
        evaluation_scores.csv
        usage_report.json

## How to Run

1. Download the project.
2. Open a terminal inside the project folder.
3. Run:

python app.py

## Evaluation
The project includes an evaluation dataset and automated scoring results.

## Token Usage
Estimated input and output token counts are recorded in usage_report.json.

## Note
This prototype uses keyword-based retrieval and rule-based guardrails.
It does not currently use an external LLM API.
