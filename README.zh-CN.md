# Noi — 离线优先视频播放器与视觉 Look-Development 工作站

> 面向本地视频播放、画面审阅、视觉风格开发、镜头配置参考和运动工具的桌面环境。

[English (US)](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · **简体中文**

Noi 是一款离线优先的桌面应用，帮助创作者集中审阅视频素材并建立一致的视觉风格。当前桌面前端使用 Python、Tk/ttk 和 Canvas；本地视频播放由 FFplay/FFmpeg 提供。原生 C++20 helper 支持部分 timecode、keyframe 和图像分析操作。

## 视觉工作流

- **视频审阅：** 通过 FFplay/FFmpeg 本地播放，提供 16:9 主视图和上下文控制。
- **工作区：** Player、Image、Look、Lens、Motion 和 Tools。
- **视觉风格开发：** 本地 LUT 库包含 15 个类别、共 150 个 LUT。
- **镜头参考：** 27 个光学配置，用于视觉比较与风格开发。
- **本地资源：** data-only mod 包和本地审阅工具。
- **原生 helper：** 使用 C++20 实现部分 timecode、keyframe 和图像分析操作。
- **Command Deck：** 按 **Ctrl+K** 搜索应用操作与本地目录。

## 环境要求

- Python 3.10 或更新版本。
- Pillow 10.4 或更新版本。
- `PATH` 中可用的 FFmpeg FFplay。
- 支持 Tk/ttk 的桌面环境。

仓库支持 Windows 和 Linux 源码工作流。当前活动界面基于 Tk/ttk 和 Canvas，并不是已经完成的 C++23/Vulkan 桌面渲染器。

## 快速开始

在全新检出后运行：

```bash
python scripts/generate_looks.py
python scripts/generate_mods.py
python scripts/prepare_assets.py
python -m pip install -e ".[test]"
python -m noi
```

应用和本地目录无需浏览器或网络服务即可工作。

## 验证安装

```bash
python -m pytest -q
python scripts/verify_ui_contract.py
python -m noi --self-check
python -m noi --release-check
```

release-check 会单独报告不可用的可选能力。如果缺少所需 provider，本地可选图像处理后端不会被视为已安装或启用。

## 实现边界

原生 C++20 helper 是 Python/Tk 前端的补充，并不是当前 GUI 渲染器。视频播放使用本地 FFplay/FFmpeg 路径。缺少测量适配器时，不会伪造硬件数值或遥测信息。

## 文档

- [构建与发布状态](BUILD_STATUS.md)
- [功能矩阵](FEATURE_MATRIX.md)
- [系统架构](ARCHITECTURE.md)
- [可视化帮助索引](VISUAL_HELP_ATLAS.md)
- [安全政策](SECURITY.md) · [贡献指南](CONTRIBUTING.md) · [许可证](LICENSE)

## 搜索关键词

离线视频播放器 · 桌面视频审阅 · LUT 库 · 色彩风格开发 · 镜头配置参考 · 创作者媒体工作站 · FFmpeg 视频播放 · Tkinter 媒体应用 · C++20 图像分析
