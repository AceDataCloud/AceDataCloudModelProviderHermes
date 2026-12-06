<!-- Generated from README.md by AceDataCloud/Index plans/plugin-readme-audit/render_channel_readmes.py. -->

# Ace Data Cloud model provider for Hermes Agent

[简体中文使用指南](README_zh_Hans.md)

![Ace Data Cloud](../assets/catalog.png)

Maintained by [Ace Data Cloud](https://platform.acedata.cloud?utm_source=github&utm_medium=referral&utm_campaign=evergreen). This plugin adds **Ace Data
Cloud** to Hermes's model and setup pickers using its published chat model catalog.
It requires Hermes 0.21.5 or later and is listed in the
[official Hermes plugin catalog](https://hermes-agent.nousresearch.com/docs/plugins/acedatacloud)
as a community plugin. It is installed separately and is not bundled with Hermes.

## Native model selection and current distribution

After this named provider plugin is installed, **Ace Data Cloud** appears in
Hermes's own `hermes model` / setup picker. Choose it, enter your Ace API Token
and select a model. The 1.1.0 author release includes the published chat catalog
across GPT, Claude, Gemini, GLM, DeepSeek, Grok, Kimi and MiMo. The first choice
remains `gpt-4.1-mini`. Check the version installed in your profile. Catalog
release 1.0.3 offers three models.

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
as Hermes 0.23.6 for the current catalog. To install author release 1.1.0
directly in this profile, run:

```sh
ace_sha=$(curl -fsSL -H 'Accept: application/vnd.github.sha' https://api.github.com/repos/AceDataCloud/AceDataCloudModelProviderHermes/commits/v1.1.0)
hermes plugins install AceDataCloud/AceDataCloudModelProviderHermes --ref "$ace_sha" --enable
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

The plugin supplies `https://api.acedata.cloud/v1`. Install and enable the
provider in each Hermes profile that should use it.

## Supported models

Release 1.1.0 includes 104 chat model IDs from the [Ace catalog](https://platform.acedata.cloud/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen).
103 support Chat Completions with the settings above. Model-specific features
and access depend on the selected model and the application's permissions. A
cached listing is available when model discovery is offline. The reviewed
[model list](../catalog.json) is checked daily against public metadata.

### Claude Sonnet 5.5 (Messages)

For `claude-sonnet-5-5`, use Hermes 0.23.5 or 0.23.6, put the raw key in
`ACEDATACLOUD_API_KEY` in this profile's `.env`, and install Hermes's
Anthropic SDK with `hermes pm install --extra anthropic` if needed. Merge
this entry into the profile's `config.yaml`. Keep the literal environment
reference and the distinct entry name shown. Hermes looks up the header by
endpoint, while **Ace Data Cloud** continues to select the wire for each model.

```yaml
providers:
  ace-messages-auth:
    base_url: https://api.acedata.cloud/v1
    extra_headers:
      Authorization: "Bearer ${ACEDATACLOUD_API_KEY}"
```

Restart Hermes, choose **Ace Data Cloud** in the picker, then select
`claude-sonnet-5-5`. For a single paid test:

```sh
hermes chat --provider acedatacloud --model claude-sonnet-5-5 -q "Reply only OK" --oneshot
```

Hermes 0.21.6 and 0.22.2 support the 103 Chat Completions models. Their native
provider API cannot switch protocols per model, so the Messages-only model is
omitted from their picker.

Calls use your Ace Data Cloud balance. See the
[current model catalog and pricing](https://platform.acedata.cloud/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen) and
your application's package rate. Hermes may not have an accurate cost estimate
for this provider; the Ace Data Cloud usage and billing records are authoritative.

## Data and permissions

- Hermes sends chat messages, configured tool schemas and tool results to
  `https://api.acedata.cloud/v1/chat/completions` or
  `https://api.acedata.cloud/v1/messages` with your API key. Model discovery
  reads `/models` at the configured inference base URL and intersects IDs
  with the reviewed catalog. The public catalog sync script needs no API key.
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

Refresh the snapshot with `python scripts/sync_model_catalog.py`. Pass
`--check` to compare without editing. Review any changes to model IDs and wire
assignments before releasing a new pin.

Validate the installable plugin before publishing:

```sh
hermes plugins validate /absolute/path/to/AceDataCloudModelProviderHermes --install-deps
```

The opt-in live catalog workflow uses Hermes 0.23.5 and checks the published pin
with a disposable profile. Runtime compatibility also runs on the legacy releases.
