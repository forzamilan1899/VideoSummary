# VideoSummary

视频转文本工具 - 自动从 YouTube、B站、本地视频中提取语音并转换为文本

## ✨ 功能特性

- 🎬 支持 YouTube、哔哩哔哩视频下载
- 📁 支持本地视频文件处理
- 🚀 GPU 加速语音识别（RTX 3060Ti 优化）
- 📝 输出纯文本和 JSON 格式
- 🔄 批量处理多个视频
- 🧹 自动清理临时文件
- 📊 实时进度显示

## 🔧 环境要求

- Python 3.10+
- CUDA 11.8+（GPU 加速）
- ffmpeg（音频处理）

## 📦 安装步骤

### 1. 安装 Python 依赖

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境（PowerShell）
.\venv\Scripts\Activate.ps1

# 激活虚拟环境（CMD）
.\venv\Scripts\activate.bat

# 安装依赖
pip install -r requirements.txt
```

### 2. 安装 ffmpeg

**方法 1：使用 Chocolatey（推荐）**
```bash
choco install ffmpeg
```

**方法 2：手动安装**
1. 下载 ffmpeg: https://ffmpeg.org/download.html
2. 解压到任意目录（如 `C:\ffmpeg`）
3. 将 `C:\ffmpeg\bin` 添加到系统 PATH

**验证安装：**
```bash
ffmpeg -version
```

### 3. 配置 CUDA（GPU 加速）

确保已安装 NVIDIA 驱动和 CUDA Toolkit 11.8+

验证 CUDA：
```bash
nvidia-smi
```

## 🚀 快速开始

### 单个视频处理

```bash
# YouTube 视频
python main.py --url "https://www.youtube.com/watch?v=xxx"

# B站视频
python main.py --url "https://www.bilibili.com/video/BV1xx411c7mD"

# 本地视频
python main.py --local "D:\videos\lecture.mp4"
```

### 批量处理

创建 `urls.txt` 文件：
```
https://www.youtube.com/watch?v=xxx
https://www.bilibili.com/video/BV1xx411c7mD
# 这是注释，会被忽略
https://www.youtube.com/watch?v=yyy
```

运行批量处理：
```bash
python main.py --batch urls.txt
```

### 高级选项

```bash
# 指定模型大小（默认 large-v3）
python main.py --url "..." --model medium

# 保留下载的视频（不删除）
python main.py --url "..." --keep-video

# 使用自定义配置文件
python main.py --url "..." --config my_config.yaml
```

## ⚙️ 配置说明

编辑 `config.yaml` 自定义配置：

```yaml
# Whisper 模型配置
whisper:
  model: large-v3          # 模型大小：tiny/base/small/medium/large-v3
  device: cuda             # 设备：cuda/cpu
  compute_type: float16    # 精度：float16/int8/float32
  vad_filter: true         # 语音活动检测（跳过静音）
  language: zh             # 语言提示：zh/en/auto

# 输出格式
output:
  formats: [txt, json]     # 输出格式：txt/json
  encoding: utf-8

# 清理策略
cleanup:
  delete_video: true       # 处理完删除视频
  delete_audio: true       # 处理完删除音频
```

## 📊 模型性能对比（RTX 3060Ti）

| 模型 | 显存占用 | 1小时视频耗时 | 中文准确率 | 推荐场景 |
|------|---------|-------------|-----------|---------|
| small | ~2GB | ~7分钟 | ⭐⭐⭐⭐ | 快速处理 |
| medium | ~5GB | ~15分钟 | ⭐⭐⭐⭐⭐ | 英文内容 |
| large-v3 | ~6-7GB | ~20-30分钟 | ⭐⭐⭐⭐⭐ | **中文首选** |

## 📁 输出格式

### 纯文本（.txt）
```
# 标题: 机器学习入门教程
# 来源: https://www.bilibili.com/video/BV1xx411c7mD
# 时长: 3600.0 秒
# 处理时间: 2026-02-14T10:30:00

这是视频的第一段内容。讲解了关于机器学习的基础知识。

接下来介绍了神经网络的原理...
```

### JSON（.json）
```json
{
  "metadata": {
    "title": "机器学习入门教程",
    "source": "https://www.bilibili.com/video/BV1xx411c7mD",
    "duration": 3600,
    "processed_at": "2026-02-14T10:30:00",
    "model": "large-v3"
  },
  "segments": [
    {
      "start": 0.0,
      "end": 15.5,
      "text": "这是视频的第一段内容..."
    }
  ],
  "full_text": "完整文本..."
}
```

## 🔍 常见问题

### B站视频下载失败

部分 B站视频需要登录才能下载。解决方法：

1. 使用浏览器登录 B站
2. 安装浏览器扩展导出 cookies（如 "Get cookies.txt"）
3. 将 `cookies.txt` 放在项目根目录
4. 重新运行程序

### GPU 显存不足

如果遇到 CUDA OOM 错误：

1. 使用更小的模型：`--model medium` 或 `--model small`
2. 修改配置使用 CPU：在 `config.yaml` 中设置 `device: cpu`
3. 降低精度：设置 `compute_type: int8`

### ffmpeg 未找到

确保 ffmpeg 已添加到系统 PATH：

```bash
# 测试 ffmpeg
ffmpeg -version

# 如果失败，检查 PATH 环境变量
echo $env:PATH  # PowerShell
echo %PATH%     # CMD
```

## 📝 项目结构

```
VideoSummary/
├── main.py                      # CLI 入口
├── config.py                    # 配置管理
├── config.yaml                  # 用户配置
├── requirements.txt             # Python 依赖
│
├── downloaders/                 # 下载器模块
│   ├── ytdlp_downloader.py     # YouTube/B站下载
│   └── local_loader.py         # 本地文件加载
│
├── processors/                  # 处理模块
│   ├── audio_extractor.py      # 音频提取
│   └── transcriber.py          # 语音识别
│
├── formatters/                  # 输出格式化
│   ├── text_formatter.py       # 纯文本输出
│   └── json_formatter.py       # JSON 输出
│
└── utils/                       # 工具模块
    ├── file_manager.py         # 文件管理
    ├── logger.py               # 日志系统
    └── progress.py             # 进度显示
```

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License
