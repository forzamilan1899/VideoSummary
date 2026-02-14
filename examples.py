"""使用示例脚本"""
from pathlib import Path
from config import Config
from utils import console

# 这个文件展示了如何在代码中使用 VideoSummary


def example_single_video():
    """示例 1：处理单个视频"""
    from main import VideoProcessor

    # 加载配置
    config = Config.load()
    config.ensure_dirs()

    # 创建处理器
    processor = VideoProcessor(config)

    # 处理视频
    url = "https://www.youtube.com/watch?v=xxx"
    processor.process_video(url, is_local=False, keep_video=False)


def example_local_video():
    """示例 2：处理本地视频"""
    from main import VideoProcessor

    config = Config.load()
    config.ensure_dirs()

    processor = VideoProcessor(config)

    # 处理本地视频
    local_path = "D:\\videos\\lecture.mp4"
    processor.process_video(local_path, is_local=True)


def example_batch_processing():
    """示例 3：批量处理"""
    from main import VideoProcessor

    config = Config.load()
    config.ensure_dirs()

    processor = VideoProcessor(config)

    # 批量处理
    url_file = Path("urls.txt")
    stats = processor.process_batch(url_file)

    console.print(f"处理完成: {stats['success']}/{stats['total']}")


def example_custom_config():
    """示例 4：自定义配置"""
    from main import VideoProcessor

    # 创建自定义配置
    config = Config.load()

    # 修改配置
    config.whisper.model = "medium"  # 使用中等模型
    config.whisper.device = "cpu"    # 使用 CPU
    config.output.formats = ["txt"]  # 只输出文本格式
    config.cleanup.delete_video = False  # 保留视频

    config.ensure_dirs()

    processor = VideoProcessor(config)
    processor.process_video("your_video_url", is_local=False)


def example_transcribe_only():
    """示例 5：仅转录（不下载）"""
    from processors import AudioExtractor, Transcriber
    from formatters import TextFormatter
    from config import Config

    config = Config.load()
    config.ensure_dirs()

    # 如果已有音频文件，直接转录
    audio_path = Path("workspace/audio/existing_audio.wav")

    if audio_path.exists():
        # 创建转录器
        transcriber = Transcriber(
            model_size="large-v3",
            device="cuda",
            compute_type="float16",
        )

        # 转录
        result = transcriber.transcribe(audio_path)

        # 保存结果
        metadata = {
            "title": "Existing Audio",
            "source": str(audio_path),
            "duration": 0,
            "processed_at": "2026-02-14",
            "model": "large-v3",
        }

        TextFormatter.save(
            config.output_dir,
            "existing_audio",
            result,
            metadata,
        )

        console.print("转录完成！")


if __name__ == "__main__":
    console.print("[bold cyan]VideoSummary 使用示例[/bold cyan]\n")
    console.print("请查看源代码了解各种使用方式")
    console.print("\n可用示例函数：")
    console.print("  - example_single_video()      # 处理单个视频")
    console.print("  - example_local_video()       # 处理本地视频")
    console.print("  - example_batch_processing()  # 批量处理")
    console.print("  - example_custom_config()     # 自定义配置")
    console.print("  - example_transcribe_only()   # 仅转录")
