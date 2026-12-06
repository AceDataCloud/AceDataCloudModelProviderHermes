"""Behavior contracts against a real Hermes checkout, without account credentials.

HERMES_SOURCE=/path/to/hermes-agent python -m unittest discover -s tests -v
"""

import os
import json
from pathlib import Path
import shutil
import re
import subprocess
import sys
import tempfile
import unittest


PLUGIN = Path(__file__).resolve().parents[1]
HERMES = Path(os.environ["HERMES_SOURCE"]).resolve()


class ProviderIntegrationTests(unittest.TestCase):
    def run_hermes(self, source, *, install=True, config=""):
        with tempfile.TemporaryDirectory(prefix="hermes-acedatacloud-test-") as temp:
            home = Path(temp)
            if install:
                destination = home / "plugins" / "acedatacloud"
                destination.mkdir(parents=True)
                for name in ("__init__.py", "plugin.yaml", "README.md", "catalog.json"):
                    shutil.copy2(PLUGIN / name, destination / name)
                (home / "config.yaml").write_text(
                    "plugins:\n  enabled: [acedatacloud]\n" + config, encoding="utf-8"
                )
            env = {
                key: value
                for key, value in os.environ.items()
                if key in {"PATH", "SYSTEMROOT", "LANG", "TMP", "TEMP"}
            }
            env.update(
                HERMES_HOME=str(home),
                HERMES_RUNTIME_DIR=str(home / "runtime"),
                PYTHONPATH=str(HERMES),
                ACEDATACLOUD_API_KEY="test-key-not-a-credential",
            )
            result = subprocess.run(
                [sys.executable, "-c", source],
                cwd=home,
                env=env,
                text=True,
                capture_output=True,
                timeout=90,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            return result.stdout

    def test_install_registers_named_provider_and_runtime_credentials(self):
        self.run_hermes(
            """
from providers import get_provider_profile
from hermes_cli.providers import resolve_provider_full, determine_api_mode
from hermes_cli.auth import resolve_api_key_provider_credentials
from hermes_cli.models import list_available_providers

p = get_provider_profile('acedatacloud')
assert p is not None
assert p.display_name == 'Ace Data Cloud'
from urllib.parse import parse_qs, urlsplit
signup = urlsplit(p.signup_url)
assert signup.netloc == 'platform.acedata.cloud' and signup.path == '/console/applications'
assert parse_qs(signup.query) == {
    'utm_source': ['hermes'], 'utm_medium': ['referral'],
    'utm_campaign': ['evergreen'],
}
resolved = resolve_provider_full('acedatacloud')
assert resolved.id == 'acedatacloud'
assert resolved.base_url == 'https://api.acedata.cloud/v1'
assert determine_api_mode('acedatacloud') == 'chat_completions'
credentials = resolve_api_key_provider_credentials('acedatacloud')
assert credentials['api_key'] == 'test-key-not-a-credential'
assert credentials['base_url'] == 'https://api.acedata.cloud/v1'
row = next(p for p in list_available_providers() if p['id'] == 'acedatacloud')
assert row['authenticated']
assert row['label'] == 'Ace Data Cloud'
print('Named provider, protocol and profile-scoped credentials resolved')
"""
        )
        self.run_hermes(
            """
from providers import get_provider_profile
assert get_provider_profile('acedatacloud') is None
print('A separate uninstalled profile has no Ace Data Cloud provider')
""",
            install=False,
        )

    def test_all_models_use_their_published_protocol(self):
        catalog = json.loads((PLUGIN / "catalog.json").read_text())
        self.run_hermes(
            "catalog = " + repr(catalog) + "\n" + """
from providers import get_provider_profile
from providers.base import ProviderProfile
from hermes_cli.runtime_provider import resolve_runtime_provider
p = get_provider_profile('acedatacloud')
has_wire = hasattr(ProviderProfile, 'api_mode_for_model')
expected = set(catalog['chat_completions'])
if has_wire:
    expected.update(catalog['anthropic_messages'])
assert len(p.fallback_models) == len(expected) and set(p.fallback_models) == expected
assert p.fallback_models[0] == 'gpt-6.2-sol'
assert 'gpt-4o-image' in expected
assert 'claude-sonnet-5-5' in catalog['chat_completions'] and 'claude-sonnet-5-5' in p.fallback_models
if has_wire:
    from hermes_cli.models import merge_profile_catalog
    assert set(merge_profile_catalog('acedatacloud', p, None)) == expected
    for mode, models in catalog.items():
        for model in models:
            route = resolve_runtime_provider(requested='acedatacloud', target_model=model)
            assert (route['provider'], route['base_url'], route['api_mode']) == (
                'acedatacloud', p.base_url, mode
            ), (model, route['api_mode'])
"""
        )

    def test_picker_recommends_sol_and_keeps_a_previous_selection(self):
        self.run_hermes("""
from unittest.mock import patch
from hermes_cli.auth_model_picker import _prompt_model_selection
from hermes_cli.models import merge_profile_catalog
from providers import get_provider_profile

profile = get_provider_profile('acedatacloud')
models = merge_profile_catalog('acedatacloud', profile, None)
# Accept the highlighted row, as when pressing Enter in the interactive picker.
with patch('hermes_cli.curses_ui.curses_radiolist', side_effect=lambda *a, **kw: kw['selected']):
    for current, expected in [('', 'gpt-6.2-sol'), ('gpt-4.1-mini', 'gpt-4.1-mini')]:
        assert _prompt_model_selection(models, current_model=current, confirm_provider='acedatacloud') == expected
""")

    def test_documented_messages_configuration(self):
        guide = (PLUGIN / "README.md").read_text()
        localized = (PLUGIN / "readme" / "README_zh_Hans.md").read_text()
        config = re.search(r"```yaml\n(providers:.*?\n)```", guide, re.S)[1]
        model_config = re.search(r"```yaml\n(model:.*?\n)```", guide, re.S)[1]
        self.assertIn(config, localized)
        self.assertIn(model_config, localized)
        self.run_hermes("""
from providers.base import ProviderProfile
if hasattr(ProviderProfile, 'api_mode_for_model'):
    from hermes_cli.config import get_custom_provider_extra_headers
    from hermes_cli.runtime_provider import resolve_runtime_provider
    ace_url = 'https://api.acedata.cloud/v1'
    assert get_custom_provider_extra_headers(ace_url) == {'Authorization': 'Bearer test-key-not-a-credential'}
    assert not get_custom_provider_extra_headers('https://example.org/v1')
    for model, mode in [('gpt-6.2-sol', 'chat_completions'), ('claude-sonnet-4-6', 'chat_completions'),
                        ('claude-sonnet-5-5', 'chat_completions')]:
        route = resolve_runtime_provider(requested='acedatacloud', target_model=model)
        assert (route['provider'], route['base_url'], route['api_mode']) == ('acedatacloud', ace_url, mode)
""", config=config)
        self.run_hermes("""
from providers.base import ProviderProfile
if hasattr(ProviderProfile, 'api_mode_for_model'):
    from hermes_cli.config import get_custom_provider_extra_headers
    from hermes_cli.runtime_provider import resolve_runtime_provider
    for model in ('claude-sonnet-4-6', 'claude-opus-4-6', 'claude-sonnet-5-5'):
        route = resolve_runtime_provider(requested='acedatacloud', target_model=model)
        assert (route['provider'], route['base_url'], route['api_mode']) == (
            'acedatacloud', 'https://api.acedata.cloud/v1', 'anthropic_messages'
        ), (model, route['api_mode'])
        assert get_custom_provider_extra_headers(route['base_url']) == {'Authorization': 'Bearer test-key-not-a-credential'}
""", config=config + model_config)

    def test_live_catalog_filter_and_unavailable_catalog(self):
        self.run_hermes(
            """
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import threading
from providers import get_provider_profile

requests = []
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        requests.append((self.path, self.headers.get('Authorization')))
        if self.path == '/unavailable/models':
            self.send_response(503)
            self.end_headers()
            return
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps({'data': [{'id': name} for name in [
            'gpt-image-2', 'gpt-4.1', 'claude-sonnet-5-5', 'gpt-4.1-mini', 'gemini-4-neon',
            'unknown-new-model', 'gpt-4o-image', 'gpt-4.1', 'deepseek-flash', 'gpt-6.2-sol'
        ]]}).encode())
    def log_message(self, *args):
        pass

server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
thread = threading.Thread(target=server.serve_forever, daemon=True)
thread.start()
try:
    profile = get_provider_profile('acedatacloud')
    base = f'http://127.0.0.1:{server.server_port}'
    models = profile.fetch_models(api_key='catalog-test', base_url=base)
    expected = {'gpt-6.2-sol', 'gpt-4.1', 'gpt-4.1-mini', 'gpt-4o-image', 'gemini-4-neon', 'deepseek-flash', 'claude-sonnet-5-5'}
    assert models[0] == 'gpt-6.2-sol' and set(models) == expected
    assert len(models) == len(expected)
    assert requests[0] == ('/models', 'Bearer catalog-test')
    assert profile.fetch_models(base_url=base + '/unavailable') is None
    print('Live catalog excludes unsupported IDs, honors base URL, handles 503')
finally:
    server.shutdown()
    server.server_close()
    thread.join()
"""
        )


if __name__ == "__main__":
    unittest.main()
