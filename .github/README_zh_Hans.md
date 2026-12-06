<!-- Generated from readme/README_zh_Hans.md by AceDataCloud/Index plans/plugin-readme-audit/render_channel_readmes.py. -->

# 在 Hermes 中使用 Ace Data Cloud 聊天模型

[English](README.md)

![Ace Data Cloud](../assets/catalog.png)

在 `hermes model` 中选择 **Ace Data Cloud**，可以用自己的 Ace 应用 Key 使用 GPT、Claude、Gemini、GLM、DeepSeek、Grok、Kimi 和 MiMo。在 Hermes 0.23.6 上，插件 **1.1.2 收录 104 个聊天模型，其中 23 个是 Claude**。默认模型是 `gpt-4.1-mini`。[模型 ID 和默认协议](../catalog.json) · [线上目录及价格](https://platform.acedata.cloud/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen)

## 安装或升级

Git 仓库名是 `AceDataCloud/ModelProviderHermes`。Hermes 目录安装和选择供应商时使用的 ID 都是 `acedatacloud`。在准备使用模型的 profile 中操作。Hermes 0.23.6 支持两种协议，也能读取当前在线目录。插件声明的最低版本是 0.21.5。在 0.21.6 和 0.22.2 上，插件 1.1.x 的选择器提供 103 项；这两个旧客户端的目录大小限制还可能影响按名称安装。

| 你的情况 | 选哪条路径 |
|---|---|
| 想安装 Hermes 官方目录审核的版本 | 选「目录安装」。用 `hermes plugins info acedatacloud` 查看目录版本和固定提交。目录版本 1.0.3 有 3 个模型。1.1.0 至 1.1.2 在 Hermes 0.23.6 上有 104 个。 |
| 当前 profile 第一次安装，想直接使用 104 个模型 | 选「作者发布版」，执行首次安装命令。 |
| 已装 1.0.3，想升级到完整目录 | 选「作者发布版」，执行替换已有安装的命令。 |

### 目录安装

```sh
hermes plugins install acedatacloud --enable
```

已有目录安装可用 `hermes plugins update acedatacloud` 跟随 Hermes 审核的版本。[Hermes 官方目录条目](https://hermes-agent.nousresearch.com/docs/plugins/acedatacloud)

### 作者发布版

先在终端取得[作者版 1.1.2](https://github.com/AceDataCloud/ModelProviderHermes/releases/tag/v1.1.2) 对应的提交。Hermes 的 `--ref` 需要完整的 40 位提交 SHA。

```sh
ace_sha=$(git ls-remote --exit-code --refs https://github.com/AceDataCloud/ModelProviderHermes.git refs/tags/v1.1.2 | cut -f1)
```

**首次安装**，当前 profile 中还没有 Ace 模型插件时运行：

```sh
hermes plugins install AceDataCloud/ModelProviderHermes --ref "${ace_sha:?Could not resolve the release tag}" --enable
```

**替换已有安装**，适用于原来通过目录或 Git 安装的插件。如手动改过插件目录里的文件，先保存自己的改动：

```sh
hermes plugins install AceDataCloud/ModelProviderHermes --ref "${ace_sha:?Could not resolve the release tag}" --force --enable
```

指定 SHA 的安装会固定在这个提交。以后升级作者版时，取新版本的 SHA，再运行替换命令。

### 确认当前 profile 已启用

```sh
hermes plugins list --json
```

找到名称为 `acedatacloud` 的那一项，查看本机的 `version` 和 `status`。按上面的作者版步骤安装后，预期是 `1.1.2` 和 `enabled`。如果安装日志提示 Python 依赖下载失败，恢复软件包源的网络访问，运行 `hermes pm install`、`hermes plugins enable acedatacloud`，再查看列表。

## 配置 Key 并选择模型

1. 登录 [Ace 应用控制台](https://platform.acedata.cloud/console/applications?utm_source=github&utm_medium=referral&utm_campaign=evergreen)，打开「通用应用」或已开通目标聊天服务的应用。
2. 复制应用的 **API Key**。要为 Hermes 单独建一个，可选 **Manage Keys → Create**。检查有效期、限额、允许的 API 及余额。受限 Key 需要获准调用所选协议的端点。
3. 运行 `hermes model`，选择 **Ace Data Cloud**，填写 Key 原文，再选模型。也可以在当前 profile 的 `.env` 中设置 `ACEDATACLOUD_API_KEY`。插件会提供 `https://api.acedata.cloud/v1`。

![在应用卡片复制 Key 或打开密钥管理](https://raw.githubusercontent.com/AceDataCloud/SunoDify/8d3d03570e73324220f111f7fe343da0792a8071/_assets/tutorial/get-api-key-en.png)

![创建专用 Key 并设置限制](https://raw.githubusercontent.com/AceDataCloud/SunoDify/8d3d03570e73324220f111f7fe343da0792a8071/_assets/tutorial/create-api-key-en.png)

如需发起一笔**收费聊天请求**，可以运行：

```sh
hermes chat --provider acedatacloud --model gpt-4.1-mini -q "Reply only OK" --oneshot
```

## 模型数量和协议

2026 年 12 月 6 日的线上目录有 104 个聊天模型。自动选择协议时，103 个走 `/v1/chat/completions`，1 个走 `/v1/messages`。插件内置模型清单，离线也能展示。每日检查会报告线上目录差异，新增模型随插件更新交付。模型权限、工具调用与图片输入取决于所选模型和应用。[本版模型清单](../catalog.json) · [线上各模型端点](https://platform.acedata.cloud/api/v1/models/)

### Claude 怎么走 Messages API

Ace 的 **23 个 Claude 型号全部开放 Messages**。其中 22 个也开放 Chat Completions，例如 `claude-sonnet-4-6` 和 `claude-opus-4-6`，插件默认给这 22 个使用 Chat Completions。Ace 上线 `claude-sonnet-5-5` 时先开放了原生 Messages 和 token 计数。这个型号目前公开的聊天协议仍然只有 Messages，所以 Hermes 会选 `/v1/messages`。Hermes 0.21.6 和 0.22.2 的选择器会省略这个仅支持 Messages 的型号。

**在 Hermes 0.23.5 或 0.23.6 上使用 Messages**，先把 Ace Key 原文放在当前 profile 的 `.env` 的 `ACEDATACLOUD_API_KEY` 中。如果缺少 Anthropic SDK，运行 `hermes pm install --extra anthropic`。把下面这项合入该 profile 的 `config.yaml`。保留示例中的条目名和环境变量引用，Hermes 会为这个 Ace 地址添加 Bearer 凭据。

```yaml
providers:
  ace-messages-auth:
    base_url: https://api.acedata.cloud/v1
    extra_headers:
      Authorization: "Bearer ${ACEDATACLOUD_API_KEY}"
```

重启 Hermes，在 **Ace Data Cloud** 下选 `claude-sonnet-5-5`，会自动使用 Messages。平时混用多个模型系列时，保持 `model.api_mode` 未设置，Hermes 会按模型选择协议。

**如果希望其他 Claude 也走 Messages**，例如 `claude-sonnet-4-6`，保留上面的凭据条目，在同一个 profile 的 `model` 段合入以下配置。建议使用专门用于 Claude 的 profile，这个设置会影响该 profile 中选择的 Ace 模型。

```yaml
model:
  provider: acedatacloud
  default: claude-sonnet-4-6
  api_mode: anthropic_messages
```

重启 Hermes 后生效。默认 ID 可以换成其他已发布的 Claude 型号。要恢复混用其他系列，移除 `model.api_mode` 并重启，即恢复自动选择协议。[Hermes 模型配置指南](https://hermes-agent.nousresearch.com/docs/user-guide/configuring-models)

## 常见问题

- **只看到三个模型**：用 `hermes plugins list --json` 查本机版本。1.0.3 提供 `gpt-4.1-mini`、`gpt-4.1` 和 `gemini-4-neon`。
- **Messages 鉴权失败**：核对当前 profile 的 Ace Key、`/v1/messages` 权限和上面的端点凭据配置。Key 请保存在凭据设置或 `.env` 中。实际费用以应用账单为准。[应用控制台](https://platform.acedata.cloud/console/applications?utm_source=github&utm_medium=referral&utm_campaign=evergreen)
- **想用音乐、图片或视频工具**：另装 [Ace Data Cloud Media 插件](https://hermes-agent.nousresearch.com/docs/plugins/acedatacloud-media)。

![Hermes 模型选择器的历史示意图](../assets/tutorial/hermes-model-picker-preview.png)

此图根据 Hermes v0.11.0 截图编辑。[图片来源](../assets/tutorial/SOURCE.md) · [当前 Hermes 选模型指南](https://hermes-agent.nousresearch.com/docs/user-guide/configuring-models)

Hermes 使用应用 Key，把聊天消息、工具定义及工具结果发送到所选推理端点。发现模型时会读取配置地址下的 `/models`。插件只注册一个模型供应商，声明的环境变量是 `ACEDATACLOUD_API_KEY`。
