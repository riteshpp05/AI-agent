import unittest
from unittest.mock import patch
import study_agent

class StudyAgentTests(unittest.TestCase):
    def test_budget(self):
        self.assertEqual(study_agent.time_budget(2, 30), 60)
        with self.assertRaises(ValueError):
            study_agent.time_budget(0, 30)
    def test_review_pass(self):
        with patch("study_agent.chat", side_effect=["draft", "revised"]) as chat:
            self.assertEqual(study_agent.make_plan("math", 2, 30, "model"), "revised")
            self.assertEqual(chat.call_count, 2)
            self.assertEqual(chat.call_args.args[1][1]["content"], "draft")
            