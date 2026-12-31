# MineAstr

MineAstr connects Minecraft NeoForge 1.21.1 to AstrBot for cross-platform chat, verified account bindings, notifications, controlled commands and optional text/image translation.

MineAstr 将 Minecraft 与 AstrBot 相连。普通聊天转发、绑定、通知和受控命令由服务端与插件协作完成。按玩家语言展示译文、内联图片和准星目标翻译需要相应的客户端功能。

## 选择版本 / Choose a version

| 用途 / Goal | 对应内容 / What to use |
| --- | --- |
| 安装公开版 / Install a release | [Releases](https://github.com/Motiquies/MineAstr/releases) · [0.8.1 的配套文件 / 0.8.1 bundle](https://github.com/Motiquies/MineAstr/releases/tag/v0.8.1) |
| 配置机器人或开发插件 / Configure the bot | [astrbot-plugin](https://github.com/Motiquies/MineAstr/tree/astrbot-plugin) · [配置字段 / Settings schema](https://github.com/Motiquies/MineAstr/blob/astrbot-plugin/_conf_schema.json) |
| 构建游戏模组 / Build the mod | [minecraft-neoforge-1.21.1](https://github.com/Motiquies/MineAstr/tree/minecraft-neoforge-1.21.1) · [中文](https://github.com/Motiquies/MineAstr/blob/minecraft-neoforge-1.21.1/README.md) · [English](https://github.com/Motiquies/MineAstr/blob/minecraft-neoforge-1.21.1/README.en.md) |

`main` 是文档索引。开发分支可分别更新，当前插件源码为 0.8.3，NeoForge 源码为 0.8.2。下载时看同一条发布记录的兼容说明。旧 Fabric 分支仅供存档。

The main branch is a documentation index. Plugin and game sources advance independently. Their development versions (0.8.3 and 0.8.2 respectively) may be ahead of published binaries. Check compatibility in the release you actually install. The old Fabric branch is archived.

## 安装 / Installation

1. 选择同一发布记录里的插件 ZIP 和运行用 JAR，按发布页提供的 SHA-256 清单校验。带 `-sources.jar` 后缀的是开发用源码包。
2. 在 AstrBot 导入插件 ZIP，在 Minecraft 安装相应的 NeoForge 模组。需要客户端功能的玩家也要安装配套模组。
3. 先验证普通消息能双向转发，再验证选定的翻译语言。安装插件本身不会配置在线模型。

Use the plugin ZIP and runtime JAR listed together in a release. Verify the published checksums. Import the ZIP in AstrBot and install the JAR in Minecraft. Players need the matching client mod for client-side features. Verify plain chat in both directions before enabling translation.

## 翻译与隐私 / Translation and privacy

翻译是可选功能。公开插件由管理员选择 AstrBot 的模型服务。具备相应适配的部署可优先使用 Index-Translate 在线 API，并让 Gemma 4 辅助翻译。公开版不预装该服务，也不附带凭据。能处理文字的接口未必能读图，两种能力要分别测试。

管理员可以调节上下文消息数。开启前应明确聊天内容、图片和上下文会发给哪些服务。排错时使用自拟测试句和无隐私的测试图，不要公开令牌、绑定码或真实聊天记录。

Translation is optional. Administrators select an AstrBot provider. A compatible integration can use the Index-Translate online API first and Gemma 4 as a fallback. This example requires a separate provider setup. Test text and images separately. Review which messages and images may leave the bridge before enabling context. Use synthetic test messages and never post credentials, binding codes or private conversations.

## Validation

The plugin uses Python regression tests and archive dependency checks. The NeoForge project uses JUnit and Gradle builds. Tests document their scope; controlled protocol tests do not establish live platform or model accuracy.

## AI assistance

Generative AI assists with implementation, documentation and testing. Project maintainers review changes and remain responsible for maintenance.
