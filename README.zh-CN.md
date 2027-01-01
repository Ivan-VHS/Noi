<div align="center">
<p align="center"><img src="docs/screenshots/01-live-player.png" alt="Noi live video player" width="100%" /></p>
<p align="center"><img src="docs/screenshots/02-look-library.png" alt="Noi visual look library" width="49%" /> <img src="docs/screenshots/03-command-deck.png" alt="Noi command deck" width="49%" /></p>

# Noi — 离线优先视频播放器与视觉风格开发工作站

**审看片段、塑造视觉风格，并让整个工作流程保持本地化。**

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

<img src="https://img.shields.io/badge/Desktop-Python%20%2B%20Tk-171717?style=for-the-badge" alt="Python Tk 桌面界面" />
<img src="https://img.shields.io/badge/Playback-FFmpeg%20%2F%20FFplay-f0c94a?style=for-the-badge" alt="FFmpeg 与 FFplay" />
<img src="https://img.shields.io/badge/Native%20helper-C%2B%2B20-171717?style=for-the-badge" alt="C++20 原生辅助模块" />
<img src="https://img.shields.io/badge/README-4_languages-f0c94a?style=for-the-badge" alt="四种语言" />
</div>

Noi 是一套离线优先的桌面环境，用于审看片段并开发统一的视觉风格。当前桌面前端采用 Python、Tk/ttk 与 Canvas；本地视频播放由 FFplay/FFmpeg 提供。C++20 原生辅助模块支持部分时间码、关键帧和图像分析操作。

## 视觉工作流程

- **Player：**在全屏 16:9 观看区域中播放本地素材，并提供上下文控制。
- **Image：**图像浏览与视觉检查工具。
- **Look：**本地 LUT 库，包含 15 个类别、共 150 个 LUT。
- **Lens：**27 种光学配置，用于视觉对比与风格开发。
- **Motion：**运动审查工具与参考资料。
- **Tools：**本地审查工具及仅包含数据的 mod 包。
- **Command Deck：**按 **Ctrl+K** 搜索应用操作与本地目录。

## 专注的本地流程

打开本地媒体 → 在 Player 中审看 → 检查图像与镜头参考 → 从本地库应用视觉风格 → 通过 Command Deck 进入工具 → 将工作数据保留在本地。

## 系统要求

- Python 3.10 或更高版本。
- Pillow 10.4 或更高版本。
- FFmpeg 提供的 FFplay 可在 `PATH` 中访问。
- 支持 Tk/ttk 的桌面环境。

仓库支持 Windows 与 Linux 源码工作流。当前活动界面基于 Tk/ttk 和 Canvas；它尚不是完整的 C++23/Vulkan 桌面渲染器。

## 快速开始

从干净的仓库检出开始：

```bash
python scripts/generate_looks.py
python scripts/generate_mods.py
python scripts/prepare_assets.py
python -m pip install -e ".[test]"
python -m noi
```

## 验证安装

```bash
python -m pytest -q
python scripts/verify_ui_contract.py
python -m noi --self-check
python -m noi --release-check
```

## 离线边界

播放与视觉资源面向本地工作流程。存在可选集成或未来开发方向，并不意味着媒体会被上传，也不意味着每一种规划中的渲染器都已经实现。当前前端和播放技术栈如上所述。

## 文档

- [构建与发布状态](BUILD_STATUS.md)
- [功能矩阵](FEATURE_MATRIX.md)
- [架构](ARCHITECTURE.md)
- [视觉帮助图谱](VISUAL_HELP_ATLAS.md)
- [安全](SECURITY.md)
- [贡献指南](CONTRIBUTING.md)
- [许可证](LICENSE)

## 项目维护者

[ Ivan-VHS ](https://github.com/Ivan-VHS)
