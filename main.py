"""VideoSummary - 视频转文本工具

用法:
    python main.py --url "https://www.youtube.com/watch?v=xxx"
    python main.py --batch urls.txt
    python main.py --local video.mp4
"""
from pathlib import Path
from typing import List, Optional
from datetime import datetime
import click
from rich.panel import Panel

from version import __version__
from config import Config
from downloaders import YtdlpDownloader, LocalLoader
from processors import AudioExtractor, Transcriber
from formatters import TextFormatter, JsonFormatter
from utils import setup_logger, FileManager, console

logger = setup_logger()


class VideoProcessor:
    """视频处理器"""

    def __init__(self, config: Config):
        self.config = config
        self.downloader = YtdlpDownloader(
            max_retries=config.download.max_retries,
            timeout=config.download.timeout,
            format_str=config.download.format,
        )
        self.local_loader = LocalLoader()
        self.audio_extractor = AudioExtractor()
        self.transcriber = Transcriber(
            model_size=config.whisper.model,
            device=config.whisper.device,
            compute_type=config.whisper.compute_type,
            vad_filter=config.whisper.vad_filter,
            language=config.whisper.language,
        )

    def process_video(self, source: str, is_local: bool = False, keep_video: bool = False) -> bool:
        """
        处理单个视频

        Args:
            source: 视频源（URL 或本地路径）
            is_local: 是否为本地文件
            keep_video: 是否保留下载的视频

        Returns:
            是否处理成功
        """
        video_path = None
        audio_path = None

        try:
            console.print(Panel(f"[bold cyan]处理视频:[/bold cyan] {source}", expand=False))

            # 1. 下载或加载视频
            if is_local:
                video_info = self.local_loader.download(source, self.config.download_dir)
            else:
                video_info = self.downloader.download(source, self.config.download_dir)

            video_path = video_info["video_path"]
            title = video_info["title"]
            safe_filename = FileManager.get_safe_filename(title)

            # 2. 提取音频
            console.print("[bold yellow]📥 提取音频...[/bold yellow]")
            audio_path = self.audio_extractor.extract(video_path, self.config.audio_dir)

            # 3. 语音识别
            console.print(f"[bold green]🎤 语音识别 ({self.config.whisper.model})...[/bold green]")
            transcription = self.transcriber.transcribe(audio_path)

            # 4. 保存输出
            console.print("[bold blue]💾 保存结果...[/bold blue]")
            metadata = {
                "title": title,
                "source": source,
                "duration": video_info["duration"],
                "processed_at": datetime.now().isoformat(),
                "model": self.config.whisper.model,
            }

            output_files = []
            if "txt" in self.config.output.formats:
                txt_path = TextFormatter.save(
                    self.config.output_dir,
                    safe_filename,
                    transcription,
                    metadata,
                    self.config.output.encoding,
                )
                output_files.append(txt_path)

            if "json" in self.config.output.formats:
                json_path = JsonFormatter.save(
                    self.config.output_dir,
                    safe_filename,
                    transcription,
                    metadata,
                    self.config.output.encoding,
                )
                output_files.append(json_path)

            # 5. 清理临时文件
            cleanup_files = []
            if not is_local and self.config.cleanup.delete_video and not keep_video:
                cleanup_files.append(video_path)
            if self.config.cleanup.delete_audio:
                cleanup_files.append(audio_path)

            FileManager.cleanup_files(cleanup_files)

            console.print(f"[bold green]✅ 处理完成![/bold green]")
            for output_file in output_files:
                console.print(f"   📄 {output_file}")

            return True

        except Exception as e:
            logger.error(f"处理失败: {source} - {e}")
            console.print(f"[bold red]❌ 处理失败: {e}[/bold red]")

            # 清理失败的临时文件
            if video_path and video_path.exists():
                FileManager.cleanup_files([video_path])
            if audio_path and audio_path.exists():
                FileManager.cleanup_files([audio_path])

            return False

        finally:
            # 释放显存
            self.transcriber.unload_model()

    def process_batch(self, url_file: Path, keep_video: bool = False) -> dict:
        """
        批量处理视频

        Args:
            url_file: URL 列表文件
            keep_video: 是否保留下载的视频

        Returns:
            处理统计信息
        """
        if not url_file.exists():
            raise FileNotFoundError(f"URL 文件不存在: {url_file}")

        # 读取 URL 列表
        with open(url_file, "r", encoding="utf-8") as f:
            urls = [line.strip() for line in f if line.strip() and not line.startswith("#")]

        total = len(urls)
        success_count = 0
        failed_urls = []

        console.print(f"\n[bold cyan]批量处理模式: 共 {total} 个视频[/bold cyan]\n")

        for idx, url in enumerate(urls, 1):
            console.print(f"\n[bold]进度: {idx}/{total}[/bold]")

            if self.process_video(url, is_local=False, keep_video=keep_video):
                success_count += 1
            else:
                failed_urls.append(url)

        # 保存失败列表
        if failed_urls:
            failed_file = self.config.output_dir / "failed_urls.txt"
            with open(failed_file, "w", encoding="utf-8") as f:
                f.write("\n".join(failed_urls))
            console.print(f"\n[yellow]失败的 URL 已保存到: {failed_file}[/yellow]")

        return {
            "total": total,
            "success": success_count,
            "failed": len(failed_urls),
        }


@click.command()
@click.option("--url", help="视频 URL（YouTube/B站）")
@click.option("--batch", type=click.Path(exists=True), help="批量处理：URL 列表文件")
@click.option("--local", type=click.Path(exists=True), help="处理本地视频文件")
@click.option("--model", type=click.Choice(["tiny", "base", "small", "medium", "large-v3"]), help="Whisper 模型大小")
@click.option("--keep-video", is_flag=True, help="保留下载的视频文件（不删除）")
@click.option("--config", type=click.Path(), default="config.yaml", help="配置文件路径")
@click.option("--version", is_flag=True, help="显示版本信息")
def main(url: Optional[str], batch: Optional[str], local: Optional[str], model: Optional[str], keep_video: bool, config: str, version: bool):
    """VideoSummary - 视频转文本工具"""

    # 显示版本信息
    if version:
        console.print(f"[bold cyan]VideoSummary v{__version__}[/bold cyan]")
        console.print("视频转文本工具 - 自动从 YouTube、B站、本地视频中提取语音并转换为文本")
        return

    # 加载配置
    cfg = Config.load(Path(config))
    cfg.ensure_dirs()

    # 覆盖模型配置
    if model:
        cfg.whisper.model = model

    # 创建处理器
    processor = VideoProcessor(cfg)

    try:
        if url:
            # 单个 URL 处理
            processor.process_video(url, is_local=False, keep_video=keep_video)

        elif local:
            # 本地文件处理
            processor.process_video(local, is_local=True, keep_video=keep_video)

        elif batch:
            # 批量处理
            stats = processor.process_batch(Path(batch), keep_video=keep_video)
            console.print(f"\n[bold green]批量处理完成![/bold green]")
            console.print(f"   总计: {stats['total']}")
            console.print(f"   成功: {stats['success']}")
            console.print(f"   失败: {stats['failed']}")

        else:
            console.print("[red]错误: 请指定 --url、--batch 或 --local 参数[/red]")
            console.print("使用 --help 查看帮助")

    except KeyboardInterrupt:
        console.print("\n[yellow]用户中断操作[/yellow]")
    except Exception as e:
        logger.error(f"程序异常: {e}", exc_info=True)
        console.print(f"[bold red]程序异常: {e}[/bold red]")


if __name__ == "__main__":
    main()
