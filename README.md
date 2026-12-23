# Study Planner Agent

A small local AI agent that creates a day-by-day study plan, then asks the model to review it against the time budget.

## Requirements
- Python 3.9 or newer (standard library only).
- Ollama running at http://127.0.0.1:11434 with a model such as llama3.2.

Install Ollama from https://ollama.com/ if needed.
Pull a model with `ollama pull llama3.2`.

## Run
In a terminal in this folder:
`python study_agent.py "Python basics" --days 7 --minutes 30`
Use `--model MODEL` to choose another installed model.
Use `python study_agent.py --help` for all options.

The model reviews its draft, but time limits are not mechanically enforced. Check the result.

Ollama cloud models send prompts to the cloud; use a local model for local-only processing.

## Tests
Run `python -m unittest -v` from this folder. Tests mock the model and do not require Ollama.

## Offline demo
Run `python demo_agent.py` for a fixed, canned example without Ollama or a model download. This is not AI-generated.
