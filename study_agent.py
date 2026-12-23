# Study Planner Agent: a local, tool-assisted study planner.
import argparse
import json
import sys
from pathlib import Path
from urllib import error, request

BASE_URL = "http://127.0.0.1:11434"

def time_budget(days, minutes):
    if days < 1 or minutes < 1: raise ValueError("Days and minutes must be positive.")
    return days * minutes

def chat(model, messages):
    payload = json.dumps({"model": model, "messages": messages, "stream": False}).encode("utf-8")
    req = request.Request(BASE_URL + "/api/chat", data=payload, headers={"Content-Type": "application/json"})
    with request.urlopen(req, timeout=180) as response:
        return json.load(response)["message"]["content"].strip()
    
def make_plan(topic, days, minutes, model):
    budget = time_budget(days, minutes)
    prompt = f"Create a day-by-day study plan for {topic}. Use {days} days, {minutes} minutes per day, {budget} minutes total. Include exercises and review."
    messages = [{"role": "user", "content": prompt}]
    draft = chat(model, messages)
    messages.append({"role": "assistant", "content": draft})
    messages.append({"role": "user", "content": "Check the plan against the time limits. Fix any issues and return only the final plan in Markdown."})
    return chat(model, messages)

def main():
    parser = argparse.ArgumentParser(description="Create a local AI study plan.")
    parser.add_argument("topic", help="What to study")
    parser.add_argument("--days", type=int, default=7)
    parser.add_argument("--minutes", type=int, default=30)
    parser.add_argument("--model", default="llama3.2")
    args = parser.parse_args()
    try:
        print(make_plan(args.topic, args.days, args.minutes, args.model))
    except ValueError as exc:
        parser.error(str(exc))
    except (OSError, KeyError) as exc:
        parser.error(f"Ollama request failed: {exc}. Check that Ollama is running and the model is available.")
if __name__ == "__main__":
    main()
