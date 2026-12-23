"""Offline demo with canned model responses; no AI model is called."""
from unittest.mock import patch
import study_agent

draft = "Day 1: Practice addition.\nDay 2: Practice subtraction."
reviewed = "Day 1 (15 min): 5 min addition basics, 10 min practice.\nDay 2 (15 min): 5 min subtraction basics, 10 min practice."

print("OFFLINE DEMO: canned responses, not AI-generated")
print("Topic: basic arithmetic | 2 days | 15 minutes per day")
with patch("study_agent.chat", side_effect=[draft, reviewed]) as mock_chat:
    plan = study_agent.make_plan("basic arithmetic", 2, 15, "demo")
print(f"Mock model calls: {mock_chat.call_count} (draft and review)")
print("Final sample plan:\n" + plan)
