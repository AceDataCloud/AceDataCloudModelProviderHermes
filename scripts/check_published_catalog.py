"""Opt-in public catalog acceptance on a prepared, unmodified Hermes release.

Run with HERMES_SOURCE set and that release's Python interpreter. This checks
the public directory and Git installation; it makes no inference requests.
"""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import urllib.request

CATALOG_MODELS = {
    "1.0.2": ("gpt-4.1-mini", "gpt-4.1"),
    "1.0.3": ("gpt-4.1-mini", "gpt-4.1", "gemini-4-neon"),
}


def main():
    source = Path(os.environ["HERMES_SOURCE"]).resolve()
    hermes_sha = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=source, text=True
    ).strip()
    assert hermes_sha == os.environ["HERMES_EXPECTED_SHA"], hermes_sha
    url = "https://hermes-agent.nousresearch.com/docs/api/plugin-catalog.json"
    with urllib.request.urlopen(url, timeout=30) as response:
        catalog = json.load(response)
    entry = next(item for item in catalog["entries"] if item["name"] == "acedatacloud")
    expected_models = CATALOG_MODELS.get(entry["version"])
    base_url = "https://api.acedata.cloud/openai"
    messages_models = []
    if entry["version"] in {"1.1.0", "1.1.1", "1.1.2"}:
        modes = json.loads((Path(__file__).resolve().parents[1] / "catalog.json").read_text())
        expected_models = modes["chat_completions"]
        messages_models = modes["anthropic_messages"]
        base_url = "https://api.acedata.cloud/v1"
    if expected_models is None:
        raise ValueError(f"No acceptance model set for catalog version {entry['version']}")
    with tempfile.TemporaryDirectory(prefix="hermes-published-catalog-") as directory:
        profile = Path(directory)
        env = {key: value for key, value in os.environ.items() if key in {
            "PATH", "SYSTEMROOT", "LANG", "TMP", "TEMP", "HOME",
        }}
        env.update(HERMES_HOME=str(profile), HERMES_RUNTIME_DIR=str(profile / "runtime"), PYTHONPATH=str(source))

        def run(*args):
            result = subprocess.run(
                [sys.executable, *args], cwd=profile, env=env,
                text=True, capture_output=True, timeout=180,
            )
            print(result.stdout, end="", flush=True)
            if result.stderr:
                print(result.stderr, file=sys.stderr, end="", flush=True)
            result.check_returncode()
            return result.stdout

        version = run("-m", "hermes_cli.main", "--version")
        run("-m", "hermes_cli.main", "plugins", "search", "acedatacloud")
        info = run("-m", "hermes_cli.main", "plugins", "info", "acedatacloud")
        assert entry["sha"][:8] in info
        run("-m", "hermes_cli.main", "plugins", "install", "acedatacloud", "--enable")
        installed = profile / "plugins" / "acedatacloud"
        sha = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=installed, text=True
        ).strip()
        assert sha == entry["sha"], (sha, entry["sha"])
        run("-m", "hermes_cli.main", "plugins", "list", "--json")
        env["ACEDATACLOUD_API_KEY"] = "test-discovery-placeholder"
        run("-c", """
from providers import get_provider_profile
from hermes_cli.models import list_available_providers
from hermes_cli.runtime_provider import resolve_runtime_provider
import json
import sys
from providers.base import ProviderProfile
base_url, messages_json, *expected_models = sys.argv[1:]
if hasattr(ProviderProfile, 'api_mode_for_model'):
    expected_models += json.loads(messages_json)
p = get_provider_profile('acedatacloud')
assert p is not None
row = next(row for row in list_available_providers() if row['id'] == 'acedatacloud')
assert row['label'] == 'Ace Data Cloud' and row['authenticated']
runtime = resolve_runtime_provider(requested='acedatacloud', target_model='gpt-4.1-mini')
assert runtime['provider'] == 'acedatacloud'
assert runtime['api_mode'] == 'chat_completions'
assert runtime['base_url'] == base_url
if 'claude-sonnet-5-5' in expected_models:
    assert resolve_runtime_provider(requested='acedatacloud', target_model='claude-sonnet-5-5')['api_mode'] == 'anthropic_messages'
assert set(p.fallback_models) == set(expected_models), p.fallback_models
print(json.dumps({'provider': row, 'models': list(p.fallback_models),
                  'base_url': runtime['base_url'], 'api_mode': runtime['api_mode']}))
""", base_url, json.dumps(messages_models), *expected_models)
        print(json.dumps({"published_catalog_install": "passed", "version": version.strip(),
                          "hermes_sha": hermes_sha, "catalog_version": entry["version"],
                          "chat_models": expected_models, "messages_models": messages_models,
                          "plugin_sha": sha, "tier": entry["tier"]}), flush=True)


if __name__ == "__main__":
    main()
