# MineAstr 0.8.2

0.8.2 接受图片已有完整等义双语的成功跳过结果：不返回译文或 OCR 展示文字，不作为失败重试。需与 AstrBot 插件 0.8.2 或更新版本配套；接口见 [外部图片翻译](EXTERNAL_TRANSLATION_API.md)。

[English](README.en.md) · [配置参考](docs/CONFIGURATION.zh-CN.md) · [更新日志](CHANGELOG.zh-CN.md) · [Changelog](CHANGELOG.md) · [外部翻译 API](EXTERNAL_TRANSLATION_API.md)

MineAstr 是面向 Minecraft 1.21.1 / NeoForge 的 AstrBot 桥接模组。它把聊天、事件和受控查询送到 AstrBot，并根据每位玩家的客户端语言显示翻译结果。

## Fork 与项目地址

- 当前社区 Fork：[Motiquies/MineAstr](https://github.com/Motiquies/MineAstr)，NeoForge 1.21.1 开发分支为 `minecraft-neoforge-1.21.1`。
- 原始上游：[Hgit-1/MineAstr](https://github.com/Hgit-1/MineAstr)。
- 沉浸画框联动 Fork：[Motiquies/ImmersivePaintings](https://github.com/Motiquies/ImmersivePaintings)，对应分支为 `1.21.1-neoforge`。

沉浸画框翻译由两个社区分支共同提供。快捷键与触发方式取决于所装的画框版本。

| 项目 | 要求 |
| --- | --- |
| MineAstr | `0.8.2` |
| Minecraft | `1.21.1` |
| NeoForge | `21.1.219` 或更高 |
| Java | `21` |
| 运行侧 | 客户端与服务端 |

## 它负责什么

- 桥接聊天、加入、离开和结构化死亡事件。
- 按客户端语言显示翻译后的聊天内容。
- 为告示牌、实体和外部图片提供准星目标译文 HUD。
- 向 AstrBot 提供服务器、玩家、背包、附近实体和区域特征查询。
- 在玩家明确允许时提供低清晰度截图。
- 与 [ChatImage](https://github.com/kitUIN/ChatImage) 可选联动，在聊天中显示 Bot 图片，并允许 Bot 端和每个客户端分别关闭图片传递。
- 提供账号绑定、可选白名单同步和严格受控的命令工具。

MineAstr 不负责替换模组文件、同步客户端目录或保存画作图片；这些分别属于 MCSync 和对应内容模组的职责。

## 部署拓扑

```text
Minecraft 客户端
  └─ MineAstr：语言、HUD、准星目标、截图授权
        ⇅ NeoForge 自定义网络
Minecraft 服务端
  └─ MineAstr：事件、查询、权限、WebSocket 桥接
        ⇅ WebSocket
AstrBot
```

服务端和 AstrBot 插件可以独立转发普通聊天。按接收者语言显示译文、准星提示、截图和画框翻译需要相应的客户端功能。

## 安装

当前分支的模组源码为 0.8.2。配套插件以 [插件分支说明](https://github.com/Motiquies/MineAstr/tree/astrbot-plugin) 为准。下载成品请用[同一发布记录](https://github.com/Motiquies/MineAstr/releases)中的文件和校验清单。详见[聊天系统](docs/CHAT_SYSTEM.zh-CN.md)。

1. 将运行用 MineAstr JAR 放入服务端的 `mods/` 目录。保留一份对应版本，源码包用于开发。
2. 把同一个 JAR 放入参与翻译功能的客户端 `mods/`。
3. 首次启动后编辑服务端 `config/mineastr-common.toml`。
4. 在 AstrBot 的 Minecraft 适配器中设置相同的 WebSocket 路径和 Token。
5. 重启服务端，并用 `/mineastr status` 检查连接状态。

最小配置：

```toml
enabled = true
websocketUrl = "ws://127.0.0.1:8765/ws"
token = "CHANGE_ME_LOCAL_ONLY"
serverId = "minecraft"
```

真实地址和 Token 只应保存在运行环境，不要提交到公开仓库。完整字段见 [配置参考](docs/CONFIGURATION.zh-CN.md)，可复制的示例位于 [`examples/`](examples/)。

## 翻译显示行为

**模型由机器人端选择。** 客户端只设置显示偏好。具备相应适配的机器人可以使用 Index-Translate 在线 API，并以 Gemma 4 辅助翻译。实际可用的模型、上下文及图像支持取决于插件和服务配置。玩家无需在客户端输入模型密钥。

按默认键 `F8` 打开 MineAstr，调整译文显示、图片接收和聊天外观。自定义键位以游戏控制设置为准。

告示牌、实体和画框共享当前准星目标的显示逻辑。

- 只在目标仍然有效时显示译文。
- 移开准星、打开界面、隐藏 HUD、切换世界或目标失效时立即清理。
- 目标 HUD 默认只显示译文，不在游戏画面旁重复原文。
- 优先复用 Create 风格悬浮文本渲染；Create 不可用时使用安全后备渲染。

普通聊天的“是否同时显示原文”是独立设置，不影响目标 HUD。

## Bot 图片与 ChatImage 联动

- 客户端内置聊天图片缩略图，ChatImage 为可选联动。
- AstrBot 插件的 `bridge_settings.relay_images_to_game` 是 Bot 端总开关。
- 客户端按 F8 后可单独关闭“接收图片消息”；偏好独立于 ChatImage 保存，实际图片发送要求客户端具备 MineAstr 内联图片或 ChatImage 能力。兼容旧 `acceptBotImages=false` 设置。
- Bot 本机临时图片会在限定大小内安全内联；公网 HTTP(S) 图片由 MineAstr 的有界后台队列获取。Bot 本机路径和图片 URL 都不会作为普通聊天正文显示。
- 内联图片经服务端限额、格式与 SHA-256 校验后分块下发，客户端写入 `cache/mineastr/chat-images/`，缓存默认保留 7 天。

启用原生聊天翻译后，MineAstr 会用未签名消息重发译文，因此不保留完整的 Secure Chat 举报链路。如果服务器需要原版签名和过滤语义，应在 AstrBot 策略中关闭原生聊天翻译。

## 与沉浸画框联动

图片翻译要求：

- 客户端和服务端均安装支持画框译文的 MineAstr 版本。
- 两端使用支持翻译的 Immersive Paintings 分支。若该分支采用手动触发，先对准画框，再按画框绑定的翻译键。使用 `F7` 的版本可再按一次取消。
- AstrBot 桥接已连接并支持图片翻译。
- 客户端开启游戏翻译和悬浮翻译。

沉浸画框从自身缓存取得完整图片，压缩后调用 MineAstr 的公共图片翻译 API。MineAstr 负责请求和 HUD，画作原图仍由 Immersive Paintings 管理。

## 常用命令

F8 设置支持滚动、撤销、恢复默认、独立图片接收偏好及快捷键开关；窗口较小时底部按钮仍保持可见。所有界面文字与单位通过语言键提供，多语言可添加或覆盖 `assets/mineastr/lang/<locale>.json`，详见 [配置参考](docs/CONFIGURATION.zh-CN.md)。`/mineastr-images on|off` 可直接更改当前玩家的服务端图片偏好。

| 命令 | 用途 |
| --- | --- |
| `/mineastr status` | 查看连接状态 |
| `/mineastr reconnect` | 立即重连 AstrBot |
| `/mineastr sign-translation status` | 查看当前告示牌缓存状态 |
| `/mineastr sign-translation set <locale> <translation>` | 写入人工译文 |
| `/mineastr sign-translation clear [locale]` | 清除当前告示牌缓存 |
| `/mineastr sign-translation clear-all` | 清空当前世界告示牌缓存，要求权限等级 4 |

## 安全默认值

- 部署前必须替换生成的 `change-me` Token。
- `enableCommandTool = false`：命令工具默认关闭。
- 截图策略默认 `ASK`：每次请求由玩家确认。
- 单人世界桥接默认关闭；启用后只影响本地集成服务器。
- 绑定同步、白名单同步和登录前绑定检查应按实际需求分别启用。

## 快速排错

| 现象 | 优先检查 |
| --- | --- |
| 日志显示“已被配置禁用” | 活动 `mineastr-common.toml` 的 `enabled` |
| 一直未连接 | `websocketUrl`、AstrBot 监听地址、防火墙和 Token |
| 告示牌能翻译，画框没有译文 | 核对两端画框的翻译联动版本、游戏里的快捷键、译文开关和机器人端的图像能力。 |
| Bot 图片只显示为 `[图片]` | 客户端 MineAstr 是否更新、F8 图片接收是否开启、Bot 端图片转发是否开启 |
| 移开准星仍显示 | 客户端是否混装旧 MineAstr 或旧画框 JAR |
| 图片请求没有结果 | AstrBot 图片能力和客户端完整图缓存 |
| 单人世界不连接 | `localWorldServerEnabled` 是否启用 |
| 服务端能连接但客户端无 HUD | 客户端版本、浮选开关和双方网络兼容性 |

排错时先确认 `mods/` 中每个 modId 只有一个 JAR，且客户端、服务端版本配对。

## 构建

```powershell
.\gradlew.bat clean test build --no-daemon
```

产物位于 `build/libs/`。

## 许可证与声明

本 NeoForge 1.21.1 分支采用 `AGPL-3.0-or-later`，详见 [LICENSE](LICENSE)、[AUTHORS.md](AUTHORS.md) 与 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

项目使用生成式 AI 辅助设计、编码、审查、测试和文档整理；所有发布内容仍由维护者负责审核与验证。

## 游戏内聊天布局（0.7.33）

每条消息按 MC、Discord 或 QQ 平台图标 + 玩家 ID + 正文排列，正文紧跟各自 ID；续行及图片使用本消息的正文缩进。机器人回复使用提问者所在平台的图标。图片保持比例并限制为缩略图。MineAstr 接管视口和输入栏绘制，保留原生输入、历史及正文链接接口。F8 的图片接收开关仍有效，新版不再要求安装 ChatImage。

## ModernUI 字体兼容

昵称使用粗体。正文通过 Minecraft 的 Font、StringSplitter 和 Component 样式 API 排版，沿用 ModernUI 3.13.0.1 已接管的 TrueType/OpenType、黑体/字体回退、抗锯齿与 Unicode 渲染；不覆盖玩家的字体设置。按逻辑文字和样式分段换行，保留粗体、颜色、链接、悬停、双向文字及 Emoji，避免把视觉顺序文字再次重排。ModernFix 5.27.20 继续负责性能优化和兼容性修复。

[ModernUI 官方说明](https://github.com/BloCamLimb/ModernUI-MC) · [ModernFix 1.21.1 补丁说明](https://github.com/embeddedt/ModernFix/wiki/1.21.1-Summary-of-Patches)

- MC 内的用户名称统一优先使用已绑定的 Minecraft 游戏名，没有绑定时使用 QQ / Discord 用户名；平台图标仍表示消息来源。普通消息、模板、引用、编辑、撤回、@ 玩家提醒与广播同步此规则；多账号时使用最早绑定的游戏名，解绑后自动切换。昵称缓存最多 512 项、30 秒到期，绑定/解绑/迁移立即失效，登录鉴权仍读取实时绑定。

0.7.27 保留整个聊天队列的连续缓动、ModernUI 滚动插值、高分辨率平台纹理和图片；F8 可以调整图片比例、聊天最大高度、动画开关、滚动/入场时长及轻移距离。详见 [本次发布说明](RELEASE_NOTES.md)。

玩家主题色支持单色、双色与三色慢速渐变（4–20 秒），仅用于昵称和消息正文，平台图标及图片保留原色。F8 提供 RGB 滑块、十六进制输入和实时预览；启用颜色须相对 #303030 达到 4.5:1 对比度，过暗颜色不可保存且不会自动提亮。服务器按 UUID 验证修改者并随世界存档保存主题，离线玩家主题也会同步。渐变色表预计算，不改动 ModernUI 字体、Unicode 排版或原有点击/悬停事件。

同一人的 QQ / Discord 消息转发到 MC 后，通过已绑定的 MC 游戏名使用同一个主题和渐变，来源图标仍为 QQ / Discord；未绑定或未设置主题时沿用默认显示。

MC 原生聊天在新版两端立即显示原文，后台译文就绪后原位更新。聊天图片支持悬停预览与左键点击查看，滚轮缩放、左键拖动、双击重置和 Esc 返回；图片与聊天共同滚动、淡入淡出。

输入栏仅显示可编辑文字，保留原版编辑框、Tab 补全、参数用法和语法错误提示。文字起点与聊天区域对齐；内部滑块有独立留白，不覆盖消息。聊天消息仍使用图标 + 玩家 ID + 正文。

![输入栏实际截图（测试账号 Dev）](docs/images/chat-input-0.7.38.png)

GIF 仅在实际渲染时播放，不可见时暂停播放及纹理上传，再次显示继续播放。

聊天和输入栏共用固定竖线与文字起点。内容换行、图片尺寸和裁剪均止于滑块前的留白边界。
