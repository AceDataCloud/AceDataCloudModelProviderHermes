import unittest

from scripts.sync_model_catalog import project


def endpoint(protocol, base, path):
    return {"protocol": protocol, "base_url": base, "path": path, "auth": "bearer"}


CHAT = endpoint("chat_completions", "https://api.acedata.cloud/v1", "/v1/chat/completions")
MESSAGES = endpoint("messages", "https://api.acedata.cloud", "/v1/messages")


class CatalogProjectionTests(unittest.TestCase):
    def project_rows(self, *rows):
        default = {"id": "gpt-6.2-sol", "type": "chat", "endpoints": [MESSAGES, CHAT]}
        return project({"data": [default, *rows]})

    def test_typed_wire_choice_and_non_chat_exclusion(self):
        catalog = self.project_rows(
            {"id": "gpt-4.1-mini", "type": "chat", "endpoints": [CHAT]},
            {"id": "image", "type": "image", "endpoints": [CHAT]},
            {"id": "messages-only", "type": "chat", "endpoints": [MESSAGES]},
        )
        self.assertEqual(catalog, {"chat_completions": ["gpt-6.2-sol", "gpt-4.1-mini"], "anthropic_messages": ["messages-only"]})

    def test_rejects_duplicate_unknown_or_foreign_routes(self):
        for model, wire in (
            ("gpt-6.2-sol", CHAT),
            ("unknown", dict(CHAT, protocol="responses")),
            ("unknown", dict(CHAT, auth="none")),
            ("unknown", dict(CHAT, base_url="https://example.com/v1")),
        ):
            with self.subTest(model=model, wire=wire), self.assertRaises(ValueError):
                self.project_rows({"id": model, "type": "chat", "endpoints": [wire]})
