<!-- Noi README · 简体中文 · top-tier repository identity v1 -->
<!-- Noi / editorial README identity 2027 -->
<div align="center">
<img src="docs/brand/readme-cover-2027.svg" alt="Noi editorial identity cover" width="100%" />
<h1>Noi — 离线优先视频播放器与视觉调色工作站</h1>
<p><strong>审看片段，塑造视觉风格，让整个工作流保持本地化。</strong></p>
<p><a href="README.md">English</a> · <a href="README.uk.md">Українська</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-CN.md">简体中文</a></p>
</div>

## 项目概览

Noi 是一款离线优先媒体工作站。Reaper .rpr 模块负责应用工作流、视觉开发策略、审阅状态和工具编排；原生 C++20 媒体内核及 FFmpeg/FFplay 提供程序负责帧分析与播放。旧版桌面兼容宿主属于过渡组件，并非目标应用运行时。

## 工作站能力

- Player：在全屏 16:9 舞台上本地播放素材，并提供上下文控制。
- Image：图像审阅与视觉检查工具。
- Look：包含 15 个类别、150 个 LUT 的本地素材库。
- Lens：27 种光学配置，用于视觉比较与 look development。
- Motion：面向运动审阅的工具与参考资料。
- Tools：本地审阅工具和仅包含数据的 mod 包。
- Command Deck：按 Ctrl+K 搜索应用操作与本地目录。

## 本地审阅流程

打开本地媒体 → 在 Player 舞台审阅 → 检查图像与镜头参考 → 从本地库应用视觉风格 → 通过 Command Deck 调用工具 → 将工作保存在本地项目数据中。

## 快速开始

`.rpr` 工作流需要 Reaper CLI/runtime。本地播放需要将 FFmpeg 的 FFplay 配置在 PATH 中。界面展示需要受支持的原生桌面宿主。支持 Windows 和 Linux 源码工作流。

```bash
reaper app.rpr
reaper reaper/noi_ecosystem.rpr
reaper reaper/application_core.rpr
reaper app.rpr --self-check
reaper reaper/tests/portfolio_adoption_v1_tests.rpr
```

## 环境要求

- Reaper CLI/runtime for application workflows.
- FFplay from FFmpeg on PATH for local playback.
- A supported native desktop host for presentation.

## 离线优先边界

播放与视觉资源针对本地工作流设计。可选集成或未来工作方向并不意味着媒体会上传，也不意味着所有规划中的渲染器都已实现。当前前端与播放技术栈以本文档描述为准。

## 架构职责

Reaper 负责工作站流程、视觉开发策略、审阅状态与工具编排。C++20 与 FFmpeg/FFplay 负责经确认的媒体/帧分析和播放边界。原生桌面呈现由宿主负责。

## 文档

- [Build and release status](docs/BUILD_STATUS.md)
- [Feature matrix](docs/FEATURE_MATRIX.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Visual Help Atlas](docs/VISUAL_HELP_ATLAS.md)
- [Security](docs/SECURITY.md)
- [Contributing](docs/CONTRIBUTING.md)
- [License](LICENSE)

## 验证

```bash
reaper reaper/noi_ecosystem.rpr
reaper reaper/application_core.rpr
reaper app.rpr --self-check
reaper reaper/tests/portfolio_adoption_v1_tests.rpr
```

## 参与贡献与许可

Contributions should preserve offline-first behavior and the documented division between Reaper workflows and the native media boundary. See [CONTRIBUTING.md](docs/CONTRIBUTING.md), [SECURITY.md](docs/SECURITY.md) and [LICENSE](LICENSE).

---

<sub>Maintained by [Ivan-VHS](https://github.com/Ivan-VHS). Local media remains local; the documented playback stack is distinct from planned or optional integrations.</sub>

## 视觉识别与证据

封面是品牌编辑素材，并非正在运行的媒体播放器截图。真实画面必须来自本地媒体文件和明确的应用构建版本；应记录媒体格式、播放后端、色彩变换和采集环境。LUT 预览只是素材库样例，不能证明某个源画面已完成处理。Local-first 意味着媒体保留在用户控制的主机上，除非某项单独说明的功能明确改变这一点。

---

> 静中见影，简中见真。
