"""VideoSummary 版本信息"""

__version__ = "1.0.0"
__author__ = "VideoSummary Team"
__description__ = "视频转文本工具 - 自动从 YouTube、B站、本地视频中提取语音并转换为文本"
__license__ = "MIT"

# 版本历史
VERSION_HISTORY = {
    "1.0.0": {
        "date": "2026-02-14",
        "changes": [
            "✨ 初始版本发布",
            "✅ 支持 YouTube/B站视频下载",
            "✅ 支持本地视频处理",
            "✅ GPU 加速语音识别（faster-whisper）",
            "✅ 批量处理功能",
            "✅ 纯文本和 JSON 输出",
            "✅ 自动清理临时文件",
            "✅ Rich 美化的命令行界面",
        ],
    }
}

# 系统要求
REQUIREMENTS = {
    "python": ">=3.10",
    "cuda": ">=11.8 (可选，用于 GPU 加速)",
    "ffmpeg": "任意版本",
}

# 支持的平台
SUPPORTED_PLATFORMS = ["Windows 10/11"]

# 支持的视频源
SUPPORTED_SOURCES = [
    "YouTube",
    "哔哩哔哩（Bilibili）",
    "本地视频文件（MP4, AVI, MKV 等）",
]

# 支持的 Whisper 模型
SUPPORTED_MODELS = ["tiny", "base", "small", "medium", "large-v3"]

# 推荐配置
RECOMMENDED_CONFIG = {
    "中文视频": "large-v3",
    "英文视频": "medium",
    "快速处理": "small",
}


def print_version_info():
    """打印版本信息"""
    print(f"VideoSummary v{__version__}")
    print(f"描述: {__description__}")
    print(f"作者: {__author__}")
    print(f"许可证: {__license__}")
    print(f"\n支持的平台: {', '.join(SUPPORTED_PLATFORMS)}")
    print(f"支持的视频源: {', '.join(SUPPORTED_SOURCES)}")
    print(f"支持的模型: {', '.join(SUPPORTED_MODELS)}")


if __name__ == "__main__":
    print_version_info()
