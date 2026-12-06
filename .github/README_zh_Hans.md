<!-- Generated from readme/README_zh_Hans.md by AceDataCloud/Index plans/plugin-readme-audit/render_channel_readmes.py. -->

# 在Hermes选择Ace Data Cloud模型：图文指南

[English](README.md)

安装官方目录中的Ace模型插件后，Hermes自己的模型/设置列表会显示**Ace Data Cloud**，可直接选当前版本支持的模型，无需手填 API 地址。它是单独安装的community插件，**不是默认预装**。当前官方第三方产品准入[要求独立插件](https://github.com/NousResearch/hermes-agent/blob/18c525b669b6ea4ba62e6967d228af21d89aa9d3/CONTRIBUTING.md#third-party-product-integrations-ship-as-a-standalone-plugin)；旧内置OpenRouter等条目不等于Ace已获默认内置许可。

## 1. 从正式目录安装

打开[Hermes官方Ace模型页](https://hermes-agent.nousresearch.com/docs/plugins/acedatacloud)，核对AceDataCloud维护者。插件运行最低需要 Hermes 0.21.5。官方目录固定到审核提交，请以目录显示的版本和 SHA 为准。

```sh
hermes plugins install acedatacloud --enable
```

用 `hermes plugins info acedatacloud` 核对目录版本和提交。Hermes 0.21.6 和 0.22.2 的在线目录上限为 2 MiB。安装当前目录入口可使用 Hermes 0.23.6。作者版 1.1.0 可按以下版本直接安装，在需要使用的每个 profile 中分别运行。

```sh
ace_sha=$(curl -fsSL -H 'Accept: application/vnd.github.sha' https://api.github.com/repos/AceDataCloud/AceDataCloudModelProviderHermes/commits/v1.1.0)
hermes plugins install AceDataCloud/AceDataCloudModelProviderHermes --ref "$ace_sha" --enable
```

## 2. 注册、登录并创建或复制Token

1. 进入[Ace Data Cloud → Applications](https://platform.acedata.cloud/console/applications?utm_source=github&utm_medium=referral&utm_campaign=evergreen)，注册或登录。
2. 打开**通用应用（General Application）**。确认聊天模型服务访问权限、[当前价格](https://platform.acedata.cloud/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen)及余额。
3. 如果卡片上还没有密钥，先点 **Create API Key（创建 API Key）**。然后复制应用卡片上的**API Key**，或在**Manage Keys → Create**新建`Hermes models`专用Token，方便单独撤销。
4. 检查有效期、消费限额、Allowed APIs；如限制API，需允许聊天及模型列表接口。通用应用Key按获准服务访问；其他专属服务Key未必有聊天权限。当前图不保证免费额度。
5. 只填Token原文，不带`Bearer `、引号或空格；`platform-...`管理Token不是生成/聊天Key。

![复制API Key或管理Key的真实脱敏Ace控制台截图](https://raw.githubusercontent.com/AceDataCloud/SunoDify/8d3d03570e73324220f111f7fe343da0792a8071/_assets/tutorial/get-api-key-en.png)

![创建专用Token并检查限制的真实控制台截图](https://raw.githubusercontent.com/AceDataCloud/SunoDify/8d3d03570e73324220f111f7fe343da0792a8071/_assets/tutorial/create-api-key-en.png)

图片来自固定SunoDify源提交，已脱敏，2026-10-18核对；图中Dify教程名称为原示例，说明Ace控制台操作，不冒充Hermes界面。

## 3. 在Hermes原生选择器填写

```sh
hermes model
```

选择 **Ace Data Cloud**，填写应用的 API Key，再选模型。1.1.0 收录线上八个系列的 104 个聊天模型，首选仍是 `gpt-4.1-mini`。其中 103 个通过 `https://api.acedata.cloud/v1/chat/completions` 调用，按上面的步骤即可使用。可以将 `ACEDATACLOUD_API_KEY` 写入当前 profile 的 `.env`。

### Claude Sonnet 5.5 的额外配置

`claude-sonnet-5-5` 走 Messages。使用 Hermes 0.23.5 或 0.23.6，将原始 Key 放入当前 profile 的 `.env` 中的 `ACEDATACLOUD_API_KEY`。如缺少 Anthropic SDK，运行 `hermes pm install --extra anthropic`。将以下条目合入该 profile 的 `config.yaml`，保留示例中的条目名和环境变量引用。

```yaml
providers:
  ace-messages-auth:
    base_url: https://api.acedata.cloud/v1
    extra_headers:
      Authorization: "Bearer ${ACEDATACLOUD_API_KEY}"
```

重启 Hermes，在 **Ace Data Cloud** 下选择 `claude-sonnet-5-5`。Hermes 会对这个模型使用 `/v1/messages`，按配置为 Ace 接口添加 Bearer 凭据。Hermes 0.21.6 和 0.22.2 的选择器提供 103 个 Chat Completions 模型，升级后可选 Messages 模型。

![官方Hermes原图编辑预览：Ace模型选择，非实际运行](../assets/tutorial/hermes-model-picker-preview.png)

此图2026-10-17根据Hermes官方历史v0.11.0模型选择器截图编辑，原拍摄日未知；**不是实际Ace GUI操作、付费输出或默认预装证据**。[原图出处与边界](../assets/tutorial/SOURCE.md)。真实named provider/key/endpoint/模型列表已在0.21.6/0.22.2合同测试中验证；不冒充当前GUI实拍。

## 4. 首用、结果与媒体任务区别

先核账户当前余额/套餐和这次消费授权。以下命令会发起**收费聊天请求**，教程没有执行该请求，不能直接当预算授权：

```sh
hermes chat --provider acedatacloud --model gpt-4.1-mini -q "Reply only OK" --oneshot
```

文字模型会直接返回回复。插件按[线上聊天目录](https://platform.acedata.cloud/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen)核对模型和传输协议。图像输入、工具调用等功能取决于具体模型及应用权限。[本版完整模型 ID 与协议](../catalog.json)。

若要Suno、Seedance、HappyHorse、GPT Image、Nano Banana，另安装[Ace媒体插件](https://hermes-agent.nousresearch.com/docs/plugins/acedatacloud-media)，选择对应toolset并阅读[中英媒体指引](https://github.com/AceDataCloud/AceDataCloudMediaHermes#find-your-service)。媒体生成只提交一次，保存task_id，pending时只查同ID；模型Provider本身不注册媒体工具，也没有媒体同ID查询接口。

## 5. 常见问题与费用/数据边界

- 没有Ace行：检查已在当前profile安装插件，非其他profile；安装前默认不显示。
- Key无效：检查原文、应用服务访问、聊天和模型列表API权限、有效期/限额/余额；别用媒体专属Key冒充聊天授权。
- 模型缺失时先核对当前 profile 的插件版本。目录版 1.0.3 只列 3 个模型。作者版 1.1.0 随包携带目录，查询失败时仍可选择。能否调用由应用权限、模型服务及余额决定。
- 429限流稍后处理，额度/余额错误先查账单；不把API错误改成成功结果，不发自动替换模型。
- 提示词、工具schema和结果发到公开Ace接口；API Key由Hermes管理。插件不读别的凭据、不运行shell/后台进程、不自更新或发送遥测。
- 费用以[Ace当前价格](https://platform.acedata.cloud/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen)、你的实际package和权威账单为准；Hermes估算可能不准确，不用历史截图/测试次数换算营收。

按名称安装会得到 Hermes 目录当前审核的提交。通过 `hermes plugins info acedatacloud` 查看版本与 SHA，再运行 `hermes plugins update acedatacloud` 升级目录安装的插件。
