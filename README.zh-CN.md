# Noi：离线视频播放器与视觉外观工作站

> 本地桌面媒体应用，用于视频播放、视觉审阅、图像外观调整、镜头配置和运动相关工具。

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · **简体中文**

## 功能
- 通过 FFplay/FFmpeg 进行离线视频播放。
- 16:9 全尺寸播放区域，配有浮动时间线、传输控制和上下文抽屉。
- Player、Image、Look、Lens、Motion 和 Tools 工作区。
- 本地画面外观资源：15 个类别中的 150 个 LUT。
- 镜头和图像资源，包括 27 个光学配置文件。
- 安全的纯数据 mod 包和本地审阅工具。
- C++20 原生辅助模块，用于部分时间码、关键帧和图像分析操作。

## 环境要求
- Python 3.10 或更高版本。
- Pillow 10.4 或更高版本。
- 视频播放需要 PATH 中可用的 FFmpeg FFplay。
- 支持 Tk/ttk 的桌面环境。

仓库支持 Windows 和 Linux。当前桌面前端使用 Tk/ttk 与 Canvas，播放后端使用 FFplay/SDL。

## 快速开始
~~~bash
python scripts/generate_looks.py
python scripts/generate_mods.py
python scripts/prepare_assets.py
python -m pip install -e ".[test]"
python -m noi
~~~

## 验证
~~~bash
python -m pytest -q
python scripts/verify_ui_contract.py
python -m noi --self-check
python -m noi --release-check
~~~

Release check 会单独报告缺失的可选能力；本地未安装神经网络放大器，并不意味着 AI 放大功能已安装或启用。

## 实现边界
当前 GUI 并不是完整的 C++23/Vulkan 桌面渲染器。C++20 原生辅助模块用于补充 Python/Tk 前端，而不是当前 GUI 渲染器。播放使用本地 FFplay/SDL 路径。没有测量适配器时，不会伪造遥测或硬件指标。

## 文档
- [构建与发布状态](BUILD_STATUS.md)
- [功能矩阵](FEATURE_MATRIX.md)
- [架构与实现说明](ARCHITECTURE.md)
- [安全](SECURITY.md)

## 参与和许可证
请参阅 [CONTRIBUTING.md](CONTRIBUTING.md) 和 [LICENSE](LICENSE)。
