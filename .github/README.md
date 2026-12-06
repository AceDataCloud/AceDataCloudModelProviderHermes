<!-- Generated from README.md by AceDataCloud/Index plans/plugin-readme-audit/render_channel_readmes.py. -->

# Ace Data Cloud model provider for Hermes Agent

[简体中文使用指南](README_zh_Hans.md)

![Ace Data Cloud](../assets/catalog.png)

Choose **Ace Data Cloud** in `hermes model` to use your Ace application key for GPT, Claude, Gemini, GLM, DeepSeek, Grok, Kimi and MiMo. With Hermes 0.23.6, plugin **1.1.2 lists 104 chat models**, including 23 Claude models. The default is `gpt-4.1-mini`. [Model IDs and default protocols](../catalog.json) · [Model catalog and pricing](https://platform.acedata.cloud/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen)

## Install and configure

The Git repository is `AceDataCloud/ModelProviderHermes`. The Hermes catalog and model picker use the provider ID `acedatacloud`. Install the plugin in the Hermes profile where you want to use it. Hermes 0.23.6 supports both protocols and the current online catalog. The plugin declares a minimum of 0.21.5. On 0.21.6 and 0.22.2 the picker offers 103 models with plugin 1.1.x, and the older clients' catalog size limit can prevent installation by name.

| Your starting point | Choose this path |
|---|---|
| I want the version reviewed for the Hermes community catalog. | Use **Catalog install**. `hermes plugins info acedatacloud` shows the catalog version and pinned commit. Catalog 1.0.3 lists 3 models. Versions 1.1.0 through 1.1.2 list 104 on Hermes 0.23.6. |
| This is a fresh profile and I want all 104 models now. | Use **Author release**, then the first-install command. |
| I already installed 1.0.3 and want the full catalog. | Use **Author release**, then the command for replacing an existing installation. |

### Catalog install

```sh
hermes plugins install acedatacloud --enable
```

For an existing catalog installation, `hermes plugins update acedatacloud` follows the Hermes-reviewed pin. [Official directory entry](https://hermes-agent.nousresearch.com/docs/plugins/acedatacloud)

### Author release

Resolve the commit for the [1.1.2 release](https://github.com/AceDataCloud/ModelProviderHermes/releases/tag/v1.1.2) in your shell. Hermes requires the full 40-character commit for `--ref`.

```sh
ace_sha=$(git ls-remote --exit-code --refs https://github.com/AceDataCloud/ModelProviderHermes.git refs/tags/v1.1.2 | cut -f1)
```

**First install** — run in a profile with no existing Ace provider:

```sh
hermes plugins install AceDataCloud/ModelProviderHermes --ref "${ace_sha:?Could not resolve the release tag}" --enable
```

**Replace an existing install** — for an existing Git/catalog copy, save any local edits to the plugin files before replacing them:

```sh
hermes plugins install AceDataCloud/ModelProviderHermes --ref "${ace_sha:?Could not resolve the release tag}" --force --enable
```

An explicit pin stays at that commit. To move it later, resolve the new release SHA and use the replacement command.

### Confirm what is installed

```sh
hermes plugins list --json
```

Find the entry named `acedatacloud`. Check its **local** `version` and `status` before opening the model picker. For the full author release above, expect `1.1.2` and `enabled`. If the installer reports a dependency download failure, restore access to your Python package index, run `hermes pm install`, then `hermes plugins enable acedatacloud` and check the list again.

## Get your Ace Data Cloud API key

1. Sign in to [Applications](https://platform.acedata.cloud/console/applications?utm_source=github&utm_medium=referral&utm_campaign=evergreen). Open **General Application** or an application with access to the chat service you want.
2. Copy the **API Key**. To issue a separate key, choose **Manage Keys → Create**. Review its expiration, usage limit, allowed APIs and balance. A restricted key needs permission for the endpoint you select.
3. Run `hermes model`, choose **Ace Data Cloud**, enter the raw API key and select a model. You can also set `ACEDATACLOUD_API_KEY` in the active profile's `.env`. The provider supplies `https://api.acedata.cloud/v1`.

![Copy an application API key or open Manage Keys](https://raw.githubusercontent.com/AceDataCloud/NanoBananaDify/2522b2f57210597af2db866445319334a1677a23/_assets/tutorial/get-api-key-en.png)

![Create a separately named key with optional restrictions](https://raw.githubusercontent.com/AceDataCloud/NanoBananaDify/2522b2f57210597af2db866445319334a1677a23/_assets/tutorial/create-api-key-en.png)

To send one **paid** chat request with your selected application:

```sh
hermes chat --provider acedatacloud --model gpt-4.1-mini -q "Reply only OK" --oneshot
```

## Supported models

The public catalog on December 6, 2026 contained 104 chat IDs. In automatic mode 103 use `/v1/chat/completions` and one uses `/v1/messages`. The picker includes a snapshot for offline use. A daily check reports changes to the public catalog. New IDs reach installed plugins through a reviewed release. Access, tool calling and image input depend on the selected model and application. [Included IDs](../catalog.json) · [Published endpoints per model](https://platform.acedata.cloud/api/v1/models/)

### Claude and the Messages API

Ace publishes **Messages for all 23 Claude IDs**. Of these, 22 also support Chat Completions, including `claude-sonnet-4-6` and `claude-opus-4-6`. The named provider uses Chat Completions for those 22 by default. Ace first published `claude-sonnet-5-5` on its native Messages and token-counting endpoints. Its published chat protocol is still Messages only, so Hermes selects `/v1/messages` for this ID. On Hermes 0.21.6 and 0.22.2 the picker omits that single Messages-only ID.

**To use Messages on Hermes 0.23.5 or 0.23.6**, put your raw Ace key in `ACEDATACLOUD_API_KEY` in the active profile's `.env`. If the Anthropic SDK is missing, run `hermes pm install --extra anthropic`. Merge this entry into the profile's `config.yaml`. Keep the distinct entry name and the literal environment reference so Hermes supplies Ace's Bearer header for this endpoint:

```yaml
providers:
  ace-messages-auth:
    base_url: https://api.acedata.cloud/v1
    extra_headers:
      Authorization: "Bearer ${ACEDATACLOUD_API_KEY}"
```

Restart Hermes and select **Ace Data Cloud**. Selecting `claude-sonnet-5-5` now automatically uses Messages. For mixed-model use, leave `model.api_mode` unset so Hermes can select the protocol for each model.

**To explicitly use Messages for a dual-protocol Claude**, such as `claude-sonnet-4-6`, keep the header entry above and merge the following keys into the same profile's `model` section. Use this setting in a profile dedicated to Claude. The override applies to the Ace models selected in that profile.

```yaml
model:
  provider: acedatacloud
  default: claude-sonnet-4-6
  api_mode: anthropic_messages
```

Restart Hermes. You can replace the default ID with another published Claude ID. Remove `model.api_mode` and restart to return to automatic selection before switching to other model families. [Hermes model configuration](https://hermes-agent.nousresearch.com/docs/user-guide/configuring-models)

## Troubleshooting and support

- **Only three models in the picker** — check the installed version with `hermes plugins list --json`. The 1.0.3 provider offers `gpt-4.1-mini`, `gpt-4.1` and `gemini-4-neon`.
- **Messages authentication fails** — check the active profile's raw Ace key, access to `/v1/messages` and the endpoint-scoped header above. Keep keys out of prompts and Git. The Ace application ledger shows actual consumption. [Applications](https://platform.acedata.cloud/console/applications?utm_source=github&utm_medium=referral&utm_campaign=evergreen)
- **Looking for music or video tools** — install the separate [Ace Data Cloud Media plugin](https://hermes-agent.nousresearch.com/docs/plugins/acedatacloud-media).

![Historical illustration of the Hermes model picker](../assets/tutorial/hermes-model-picker-preview.png)

This illustration uses an edited Hermes v0.11.0 screenshot. [Image source](../assets/tutorial/SOURCE.md) · [Current Hermes model picker guide](https://hermes-agent.nousresearch.com/docs/user-guide/configuring-models)

## Data and permissions

Hermes sends messages, tool schemas and tool results to the selected inference endpoint using your application key. Model discovery reads `/models` at the configured base URL. The provider registers one profile and declares one environment variable, `ACEDATACLOUD_API_KEY`. It does not collect telemetry.

## Development

With a prepared Hermes checkout and its interpreter:

```sh
HERMES_SOURCE=/absolute/path/to/hermes-agent python -m unittest discover -s tests -v
hermes plugins validate /absolute/path/to/ModelProviderHermes --install-deps
```

Refresh the offline snapshot with `python scripts/sync_model_catalog.py`, or pass `--check` to compare it with public metadata. Review the IDs and protocol assignments before publishing a new version.
