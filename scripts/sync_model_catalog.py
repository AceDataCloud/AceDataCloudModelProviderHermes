"""Refresh or check the reviewed offline model list against the public Ace catalog."""

import argparse
import json
from pathlib import Path
from urllib.request import Request, urlopen

SOURCE = "https://platform.acedata.cloud/api/v1/models/"
SNAPSHOT = Path(__file__).resolve().parents[1] / "catalog.json"
DEFAULT_MODEL = "gpt-6.2-sol"
WIRES = {
    "chat_completions": ("https://api.acedata.cloud/v1", "/v1/chat/completions", "chat_completions"),
    "messages": ("https://api.acedata.cloud", "/v1/messages", "anthropic_messages"),
}


def project(payload):
    models = {mode: [] for _, _, mode in WIRES.values()}
    seen = set()
    for row in payload["data"]:
        if row["type"] != "chat":
            continue
        model = row["id"]
        if not isinstance(model, str) or not model.strip() or model in seen:
            raise ValueError(f"Invalid or duplicate chat model ID: {model!r}")
        seen.add(model)
        endpoints = {(e["protocol"], e["base_url"], e["path"], e["auth"]) for e in row["endpoints"]}
        for protocol, (base, path, mode) in WIRES.items():
            if (protocol, base, path, "bearer") in endpoints:
                models[mode].append(model)
                break
        else:
            raise ValueError(f"No supported endpoint for {model}")
    if DEFAULT_MODEL not in models["chat_completions"]:
        raise ValueError(f"Default model {DEFAULT_MODEL} is missing its Chat Completions endpoint")
    for ids in models.values():
        ids.sort(key=lambda model: (model != DEFAULT_MODEL, model))
    return models


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    request = Request(SOURCE, headers={"Accept": "application/json", "User-Agent": "AceDataCloud-Hermes-Catalog"})
    with urlopen(request, timeout=25) as response:
        catalog = project(json.load(response))
    rendered = json.dumps(catalog, indent=2) + "\n"
    if args.check:
        if SNAPSHOT.read_text() != rendered:
            raise SystemExit("Public chat catalog changed. Run scripts/sync_model_catalog.py and review the diff.")
    else:
        SNAPSHOT.write_text(rendered)


if __name__ == "__main__":
    main()
