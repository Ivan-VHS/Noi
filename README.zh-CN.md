# Noi 1.5.2 — CineCore Compact

**Noi** 是一款以 FFplay / FFmpeg 为核心的本地桌面视频播放器与逐帧审看工作空间。

[Українська](README.uk.md) · [English (US)](README.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

## 产品定位

Noi 将视频播放、画面调整、电影风格预设和逐帧审看整合在一个桌面应用中。视频始终是主要工作区域；专业工具分布在六个工作区：**Player**、**Image**、**Look**、**Lens**、**Motion** 和 **Tools**。

## 1.5.2 版本线中的功能

- 通过 FFplay / FFmpeg 播放本地文件和受支持的媒体流。
- 播放队列、定位、逐帧步进、播放速度、截图和全屏。
- 音轨与字幕轨选择、音量控制和音画同步偏移。
- 亮度、对比度、饱和度、锐化、降噪以及 FFmpeg 支持的画面滤镜。
- **150 个 LUT**，分布在 **15 个类别**；**27 个光学风格配置**；**33 个安全的 `.noi-mod` 数据包**。
- 登记了 399 个操作项的 Command Deck、本地设置、媒体元数据和审看标记。
- C++20 辅助核心、Reaper 契约和打包脚本。

## 能力边界

FFplay / FFmpeg 负责解复用、解码、视频呈现、音频输出和音视频同步。HDR 与硬件解码取决于 FFmpeg 构建、GPU 驱动、操作系统和显示设备。AI 放大仅在兼容的本地 provider 通过能力检测后启用；仓库不包含模型权重。GLSL 文件是未来合成器资源，当前 FFplay 路径不宣称实时运行这些 shader。示意示波器不等于真实测量的 waveform、vectorscope 或 RGB parade。没有测量适配器时，不会伪造 GPU、显存、温度或帧延迟数据。光学预设是风格化滤镜近似，不是物理镜头模型。“666”只是产品代号，不是位深标准；不保证 FP16 输出。

当前界面使用 Tk/ttk，视频表面由 FFplay/SDL 提供。C++20 库是辅助核心，不是完整 GUI 的替代品。

## 从源码运行

需要 Python 3.10+、Tk，以及包含 `ffplay`、`ffmpeg`（建议也包含 `ffprobe`）的 FFmpeg。可通过 PATH 或 `NOI_FFMPEG_DIR` 指定运行文件。

### Windows

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe scripts/generate_looks.py
.\.venv\Scripts\python.exe scripts/generate_mods.py
.\.venv\Scripts\python.exe scripts/prepare_assets.py
.\.venv\Scripts\python.exe -m pip install -e ".[test]"
.\.venv\Scripts\python.exe -m noi
```

### Linux

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python scripts/generate_looks.py
python scripts/generate_mods.py
python scripts/prepare_assets.py
python -m pip install -e ".[test]"
python -m noi
```

生成脚本会创建 Noi 原创 LUT、shader 资源和仅包含数据的 mod；资源准备脚本会在安装前复制运行时契约和素材。

## 验证

```bash
python -m pytest -q
python -m noi --self-check
python -m noi --verify-ui-contract
python -m noi --release-check
python scripts/verify_ui_contract.py
python scripts/verify_gui.py
cmake -S native -B build/native -DCMAKE_BUILD_TYPE=Release
cmake --build build/native --config Release
ctest --test-dir build/native --output-on-failure
```

自动化构建状态以当前提交的 GitHub Actions workflow 为准；历史报告不能替代当前 CI 结果。

## 文档

- [产品路线图](docs/ROADMAP.md)
- [架构说明](docs/ARCHITECTURE_2027_RU.md)
- [功能矩阵](FEATURE_MATRIX.md)
- [验证记录](docs/VERIFICATION.md)
- [更新日志](CHANGELOG.md)

Noi 默认本地运行，不需要账户、广告、分析服务或遥测。mod 包只接受经过验证且参数受限的 JSON manifest，不支持包内可执行代码。请查看 `LICENSE`、`THIRD_PARTY_NOTICES.md` 和 `SECURITY.md`。
