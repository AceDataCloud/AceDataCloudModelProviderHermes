"""Ace Data Cloud's named Hermes model provider."""

import json
from pathlib import Path
from urllib.request import Request

from hermes_cli.urllib_security import open_credentialed_url
from providers import register_provider
from providers.base import ProviderProfile


CATALOG = json.loads(Path(__file__).with_name("catalog.json").read_text())
DEFAULT_MODEL = "gpt-4.1-mini"
CHAT_MODELS = (DEFAULT_MODEL, *(m for m in CATALOG["chat_completions"] if m != DEFAULT_MODEL))
MESSAGES_MODELS = frozenset(CATALOG["anthropic_messages"])
PER_MODEL_WIRE = hasattr(ProviderProfile, "api_mode_for_model")


class AceDataCloudProfile(ProviderProfile):
    def api_mode_for_model(self, model, *, api_key=None):
        if model in MESSAGES_MODELS:
            return "anthropic_messages"
        return None

    def fetch_models(self, *, api_key=None, base_url=None, timeout=8.0):
        """Use typed IDs so chat models with image output survive Hermes's name heuristics."""
        url = (base_url or self.base_url).rstrip("/") + "/models"
        headers = {"Accept": "application/json", "User-Agent": "AceDataCloud-Hermes"}
        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"
        try:
            with open_credentialed_url(Request(url, headers=headers), timeout=timeout) as response:
                data = json.load(response)
            items = data if isinstance(data, list) else data["data"]
            if not isinstance(items, list):
                return None
            available = {row["id"] for row in items if isinstance(row, dict) and isinstance(row.get("id"), str)}
            return [model for model in self.fallback_models if model in available]
        except (OSError, ValueError, KeyError, TypeError):
            return None


register_provider(
    AceDataCloudProfile(
        name="acedatacloud",
        display_name="Ace Data Cloud",
        description="Chat models from the Ace Data Cloud catalog",
        signup_url=("https://platform.acedata.cloud/console/applications"
                    "?utm_source=hermes&utm_medium=referral&utm_campaign=evergreen"),
        env_vars=("ACEDATACLOUD_API_KEY",),
        base_url="https://api.acedata.cloud/v1",
        api_mode="chat_completions",
        auth_type="api_key",
        fallback_models=CHAT_MODELS + (tuple(sorted(MESSAGES_MODELS)) if PER_MODEL_WIRE else ()),
        model_capabilities={
            "gpt-4.1-mini": {"supports_tools": True, "supports_reasoning": False},
            "gemini-4-neon": {"supports_tools": True, "supports_reasoning": True},
            "gpt-4.1": {"supports_tools": True, "supports_reasoning": False},
        },
    )
)
