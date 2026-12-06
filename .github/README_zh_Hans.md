<!-- Generated from readme/README_zh_Hans.md by AceDataCloud/Index plans/plugin-readme-audit/render_channel_readmes.py. -->

# 在Hermes选择Ace Data Cloud模型：图文指南

[English](README.md)

安装官方目录中的Ace模型插件后，Hermes自己的模型/设置列表会显示**Ace Data Cloud**，可直接选当前版本支持的模型，无需手填 API 地址。它是单独安装的community插件，**不是默认预装**。当前官方第三方产品准入[要求独立插件](https://github.com/NousResearch/hermes-agent/blob/18c525b669b6ea4ba62e6967d228af21d89aa9d3/CONTRIBUTING.md#third-party-product-integrations-ship-as-a-standalone-plugin)；旧内置OpenRouter等条目不等于Ace已获默认内置许可。

## 1. 从正式目录安装

打开[Hermes官方Ace模型页](https://hermes-agent.nousresearch.com/docs/plugins/acedatacloud)，核对AceDataCloud维护者。插件运行最低需要 Hermes 0.21.5。官方目录固定到审核提交，请以目录显示的版本和 SHA 为准。

```sh
hermes plugins install acedatacloud --enable
```

用 `hermes plugins info acedatacloud` 核对目录版本和提交。Hermes 0.21.6 和 0.22.2 的在线目录上限为 2 MiB。安装当前目录入口可使用 Hermes 0.23.5。作者版 1.0.3 可按以下提交直接安装，在需要使用的每个 profile 中分别运行。

```sh
hermes plugins install AceDataCloud/AceDataCloudModelProviderHermes --ref 5e019277ff45ff14097a6d18d40abace46919719 --enable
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

选择**Ace Data Cloud**，在凭据输入位置粘贴自己的Key，再选 **gpt-4.1-mini** 或 **gpt-4.1**。插件 1.0.3 起也可选择 **gemini-4-neon**。不要把Key写进聊天或Git。环境方式可将`ACEDATACLOUD_API_KEY`放入当前profile的secret `.env`，不放非secret `config.yaml`。

插件给出`https://api.acedata.cloud/openai`和`chat_completions`传输，不需要custom-provider YAML。安装后出现原生行不等于无需安装就默认可选。

![官方Hermes原图编辑预览：Ace模型选择，非实际运行](../assets/tutorial/hermes-model-picker-preview.png)

此图2026-10-17根据Hermes官方历史v0.11.0模型选择器截图编辑，原拍摄日未知；**不是实际Ace GUI操作、付费输出或默认预装证据**。[原图出处与边界](../assets/tutorial/SOURCE.md)。真实named provider/key/endpoint/模型列表已在0.21.6/0.22.2合同测试中验证；不冒充当前GUI实拍。

## 4. 首用、结果与媒体任务区别

先核账户当前余额/套餐和这次消费授权。以下命令会发起**收费聊天请求**，教程没有执行该请求，不能直接当预算授权：

```sh
hermes chat --provider acedatacloud --model gpt-4.1-mini -q "Reply only OK" --oneshot
```

聊天直接返回文字，不返回媒体task_id。支持对应版本所列模型的文本聊天、流式工具调用和工具结果续轮。不宣称全catalog、Responses、Messages、vision或可配置reasoning全支持。

若要Suno、Seedance、HappyHorse、GPT Image、Nano Banana，另安装[Ace媒体插件](https://hermes-agent.nousresearch.com/docs/plugins/acedatacloud-media)，选择对应toolset并阅读[中英媒体指引](https://github.com/AceDataCloud/AceDataCloudMediaHermes#find-your-service)。媒体生成只提交一次，保存task_id，pending时只查同ID；模型Provider本身不注册媒体工具，也没有媒体同ID查询接口。

## 5. 常见问题与费用/数据边界

- 没有Ace行：检查已在当前profile安装插件，非其他profile；安装前默认不显示。
- Key无效：检查原文、应用服务访问、聊天和模型列表API权限、有效期/限额/余额；别用媒体专属Key冒充聊天授权。
- 模型缺失：核对已安装的插件版本。1.0.2 提供 gpt-4.1-mini 和 gpt-4.1，1.0.3 起增加 gemini-4-neon。模型目录暂时不可达时，已安装版本仍保留已验证的模型列表。
- 429限流稍后处理，额度/余额错误先查账单；不把API错误改成成功结果，不发自动替换模型。
- 提示词、工具schema和结果发到公开Ace接口；API Key由Hermes管理。插件不读别的凭据、不运行shell/后台进程、不自更新或发送遥测。
- 费用以[Ace当前价格](https://platform.acedata.cloud/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen)、你的实际package和权威账单为准；Hermes估算可能不准确，不用历史截图/测试次数换算营收。

本中文指南随源码版本1.0.2提供。GitHub源码发布与Hermes目录审核版本分开：按名称安装得到目录当前固定的commit，新文案和带来源参数的native signup链接只在该commit被目录采用后到达用户。升级时先查看目录版本与SHA，再运行`hermes plugins update acedatacloud`。本文没有发送新的付费请求。
