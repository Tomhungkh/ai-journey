# ai journey
A command-line tool that turns unstructured text into structured JSON using an LLM

## What it does
1. Validates and reads the text
2. Send it to the LLM with a fixed output schema
3. Parses the reply into a typed object
4. Prints the result as indented JSON
5. Fails gracefully on missing files, API errors, and non-JSON replies

The schema is two fields: `topic` (a short label) and `answer` (a concise summary).

## Quickstart
```bash
git clone https://github.com/Tomhungkh/ai-journey.git
cd ai-journey
uv sync

# create .env with
LLM_API_KEY=sk-...
LLM_BASE_URL=https://api.deepseek.com
LLM_MODEL=deepseek-chat

uv run practice.py sample.txt

## Example

{
  "topic": "Standup 1 Dec",
  "answer": "Tom: finish eval script by Friday. Priya: pick vector DB by Tuesday. Decision: skip reranking until after the demo."
}

## Notes

- Cost: roughly $0.0002 per document.
- Requires Python 3.13+ and uv.
- Built as week 1 of a 16-week AI engineering study plan.