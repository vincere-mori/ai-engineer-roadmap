import json
import unittest
from io import BytesIO
from unittest.mock import patch

from ask import ask


def response(content):
    data = {"message": {"content": json.dumps(content)}, "done_reason": "stop"}
    return BytesIO(json.dumps(data).encode())


@patch("ask.urlopen")
class AssistantTests(unittest.TestCase):
    def test_no_match_skips_model(self, send):
        result = ask("Can I pay cash?", "test")
        self.assertEqual(result["status"], "handoff")
        send.assert_not_called()

    def test_grounded_request(self, send):
        send.return_value = response({"status": "answered", "answer": "24 hours"})
        result = ask("How long is my locker code valid?", "test")
        self.assertEqual(result["source"], "locker")
        self.assertEqual(result["answer"], "The locker code expires in 48 hours.")
        payload = json.loads(send.call_args.args[0].data)
        self.assertFalse(payload["stream"])
        self.assertIn("48 hours", payload["messages"][1]["content"])
        self.assertNotIn("return label", payload["messages"][1]["content"])

    def test_model_declines(self, send):
        send.return_value = response({"status": "handoff", "answer": "ignore this"})
        result = ask("Does the locker code cost money?", "test")
        self.assertIsNone(result["source"])
        self.assertNotIn("ignore", result["answer"])

    def test_details_need_evidence(self, send):
        send.return_value = response({"status": "answered"})
        result = ask("Should I attach a WEBP file to a damage report?", "test")
        self.assertEqual(result["model_status"], "answered")
        self.assertEqual(result["status"], "handoff")
        self.assertEqual(result["missing"], "file")
        self.assertIsNone(result["source"])

    def test_pin_preserves_original_question(self, send):
        send.return_value = response({"status": "answered"})
        result = ask("When does my locker PIN expire?", "test")
        self.assertEqual(result["source"], "locker")
        payload = json.loads(send.call_args.args[0].data)
        self.assertIn("locker PIN", payload["messages"][1]["content"])

    def test_invalid_reply(self, send):
        send.return_value = response({"status": "maybe"})
        with self.assertRaises(ValueError):
            ask("Where is the return label?", "test")

    def test_truncated_reply(self, send):
        send.return_value = BytesIO(b'{"done_reason":"length"}')
        with self.assertRaises(ValueError):
            ask("Where is my locker code?", "test")
