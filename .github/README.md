<!-- Generated from README.md by AceDataCloud/Index plans/plugin-readme-audit/render_channel_readmes.py. -->

# Ace Data Cloud model provider for Hermes Agent

[简体中文使用指南](README_zh_Hans.md)

![Ace Data Cloud](../assets/catalog.png)

Maintained by [Ace Data Cloud](https://platform.acedata.cloud?utm_source=github&utm_medium=referral&utm_campaign=evergreen). This plugin adds **Ace Data
Cloud** to Hermes's model and setup pickers using its public Chat Completions API.
It requires Hermes 0.21.5 or later and is listed in the
[official Hermes plugin catalog](https://hermes-agent.nousresearch.com/docs/plugins/acedatacloud)
as a community plugin. It is installed separately and is not bundled with Hermes.

## Native model selection and current distribution

After this named provider plugin is installed, **Ace Data Cloud** appears in
Hermes's own `hermes model` / setup picker. Choose it, enter your Ace API Token
and select a model from the installed plugin. Both `gpt-4.1-mini` and `gpt-4.1` are
available in catalog version 1.0.2. `gemini-4-neon` requires plugin version 1.0.3
or newer. The profile supplies the endpoint and Chat Completions transport.

This is an official-catalog **community plugin**, installed separately. A fresh
Hermes installation does not list Ace until the plugin is installed: it is not
bundled or enabled by default. Hermes's current
[third-party integration policy](https://github.com/NousResearch/hermes-agent/blob/18c525b669b6ea4ba62e6967d228af21d89aa9d3/CONTRIBUTING.md#third-party-product-integrations-ship-as-a-standalone-plugin)
requires new vendor integrations to remain standalone; the presence of older
bundled providers is not approval for adding another vendor to core.

The [official model configuration guide](https://hermes-agent.nousresearch.com/docs/user-guide/configuring-models)
shows the real Models → Change → provider/model picker. Its historical screenshots
show other providers, not an Ace run. The named Ace picker and credential/endpoint
resolution are validated against unmodified Hermes 0.21.6 and 0.22.2 in fresh profiles;
this does not claim default bundling, a current GUI run, or new paid inference.

For music, video and images, install the separate
[Ace Data Cloud Media](https://hermes-agent.nousresearch.com/docs/plugins/acedatacloud-media)
plugin and enable the service toolset you need. It supports service-name discovery
and [Suno, Seedance, HappyHorse, GPT Image and Nano Banana guides](https://github.com/AceDataCloud/AceDataCloudMediaHermes#find-your-service).
The model provider itself adds no media tools.

![Edited preview of the Hermes model picker with Ace; not an actual runtime screenshot](../assets/tutorial/hermes-model-picker-preview.png)

**Official-screenshot edit preview, not an Ace execution screenshot.** Edited
2026-10-17 from the official historical v0.11.0 screenshot (capture date unknown).
It illustrates the provider/model picker after installation, not default bundling,
new paid calls or current GUI validation. [Source and limits](../assets/tutorial/SOURCE.md).

## Get your Ace Data Cloud API key

1. Open [Ace Data Cloud → Applications](https://platform.acedata.cloud/console/applications?utm_source=github&utm_medium=referral&utm_campaign=evergreen). Sign in, or register an account first.
2. Open **General Application**. A general key can use the services available to your account; a dedicated application's key is limited to its service. Check the required service/model access and [current pricing](https://platform.acedata.cloud/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen).
3. If no key is shown on the application card, choose **Create API Key**. Copy the **API Key**, or open **Keys / Manage Keys → Create** to create a separate key for this integration. Give it a recognizable name so you can revoke or rotate it independently.
4. When creating a key, review **Expiration Time**, **Set Usage Limitation**, and **Allowed APIs**. Enable only the restrictions you need, allow the operations you will call, then click **Create** and copy the token from the key list. Task lookup does not grant permission to submit a generation. Confirm the application's balance can cover your first request; any trial allowance is whatever your account currently displays.
5. Copy only the token value, without quotation marks, spaces, or `Bearer `. An API Key / API Token field expects this raw value; only a manually configured HTTP `Authorization` header needs the `Bearer ` prefix. A `platform-...` account-management token cannot replace a generation API key.

![Copy an application API key or open Manage Keys](https://raw.githubusercontent.com/AceDataCloud/NanoBananaDify/2522b2f57210597af2db866445319334a1677a23/_assets/tutorial/get-api-key-en.png)

![Create a separately named key with optional restrictions](https://raw.githubusercontent.com/AceDataCloud/NanoBananaDify/2522b2f57210597af2db866445319334a1677a23/_assets/tutorial/create-api-key-en.png)

Save the key in the client's credential store or the environment variable shown below. Never put it in a prompt, shared workflow, screenshot, or Git commit. If authentication fails, check the full copied value, application/service access, expiration, usage limit, and balance before creating another key.

## Install and configure

```sh
hermes plugins install acedatacloud --enable
hermes model
```

Run `hermes plugins info acedatacloud` to check the catalog version and pin.
Hermes 0.21.6 and 0.22.2 cap the live catalog at 2 MiB. Use a current client such
as Hermes 0.23.5 to install from the current catalog. To install author release
1.0.3 by its exact source pin, use:

```sh
hermes plugins install AceDataCloud/AceDataCloudModelProviderHermes --ref 5e019277ff45ff14097a6d18d40abace46919719 --enable
```

Choose **Ace Data Cloud**, enter your API key, then select an available model. Get a key from your application in the
[Ace Data Cloud console](https://platform.acedata.cloud/console/applications?utm_source=github&utm_medium=referral&utm_campaign=evergreen).
Enable the required chat service on that application. Keys scoped to other
services cannot make chat requests.

For an environment-based setup, set `ACEDATACLOUD_API_KEY` in the active Hermes
profile's `.env` file. Keep credentials out of `config.yaml` and source control.
Then run:

```sh
hermes chat --provider acedatacloud --model gpt-4.1-mini -q "Reply only OK" --oneshot
```

The plugin supplies the base URL `https://api.acedata.cloud/openai` and the
`chat_completions` transport. No custom-provider YAML is needed. Install it in
each Hermes profile that should use it.

## Supported models

Version 1.0.2 offers `gpt-4.1-mini` and `gpt-4.1`. Version 1.0.3 also offers
`gemini-4-neon`. The listed models support text conversations, streamed tool
calls and subsequent tool-result turns. Each plugin version retains its tested
model list in the picker when the remote listing is unavailable.

Ace Data Cloud's shared `/models` response also contains image-generation and
other-protocol models. They are intentionally excluded. This plugin does not
claim support for the full catalog, Responses, Messages, vision, prompt caching
or configurable reasoning. New model families will be added after validating
their Hermes transport behavior.

Calls use your Ace Data Cloud balance. See the
[current model catalog and pricing](https://platform.acedata.cloud/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen) and
your application's package rate. Hermes may not have an accurate cost estimate
for this provider; the Ace Data Cloud usage and billing records are authoritative.

## Data and permissions

- Hermes sends chat messages, configured tool schemas and tool results to
  `https://api.acedata.cloud/openai/chat/completions` with your API key. Model
  discovery calls `https://api.acedata.cloud/openai/models` through Hermes's
  standard credentialed client. A user-configured base URL overrides both.
- The plugin declares only `ACEDATACLOUD_API_KEY`; Hermes manages that secret.
  It does not read other applications' credentials, write files, run shell
  commands, start background processes, install dependencies or update itself.
- It registers one model-provider profile. There are no tools, hooks,
  middleware, telemetry or automatic model fallbacks in the plugin.
- Updates installed from the Hermes catalog require a reviewed SHA pin update
  and `hermes plugins update acedatacloud`.

## Troubleshooting and support

For authentication errors, check the active profile's key and application
permissions. For quota or credit errors, inspect the application's balance.
For rate limits, retry later. The plugin leaves API errors to Hermes's standard
error handling rather than converting them into successful responses.

Report plugin issues in this repository. Account and billing support is
available through the [Ace Data Cloud console](https://platform.acedata.cloud?utm_source=github&utm_medium=referral&utm_campaign=evergreen).

## Development

Tests use a real Hermes checkout, isolated temporary homes and a local HTTP
server. CI uses Hermes's official validation action against the stable release
and a pinned main commit. With a prepared Hermes interpreter, run:

```sh
HERMES_SOURCE=/absolute/path/to/hermes-agent python -m unittest discover -s tests -v
```

Validate the installable plugin before publishing:

```sh
hermes plugins validate /absolute/path/to/AceDataCloudModelProviderHermes --install-deps
```

The opt-in live catalog workflow uses Hermes 0.23.5 and checks the published pin
with a disposable profile. Runtime compatibility also runs on the legacy releases.
