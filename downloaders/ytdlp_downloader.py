"""yt-dlp 下载器（支持 YouTube 和 B站）"""
from pathlib import Path
from typing import Dict, Any
import yt_dlp
from downloaders.base import BaseDownloader
from utils.logger import setup_logger
from utils.file_manager import FileManager

logger = setup_logger()


class YtdlpDownloader(BaseDownloader):
    """yt-dlp 下载器"""

    def __init__(self, max_retries: int = 3, timeout: int = 300, format_str: str = "bestvideo+bestaudio"):
        self.max_retries = max_retries
        self.timeout = timeout
        self.format_str = format_str

    def download(self, source: str, output_dir: Path) -> Dict[str, Any]:
        """下载视频"""
        FileManager.ensure_dir(output_dir)

        # yt-dlp 配置
        ydl_opts = {
            "format": self.format_str,
            "outtmpl": str(output_dir / "%(title)s.%(ext)s"),
            "retries": self.max_retries,
            "socket_timeout": self.timeout,
            "quiet": False,
            "no_warnings": False,
            "extract_flat": False,
            # 合并视频和音频
            "merge_output_format": "mp4",
        }

        # 如果有 cookies 文件，使用它
        cookies_file = Path("cookies.txt")
        if cookies_file.exists():
            ydl_opts["cookiefile"] = str(cookies_file)
            logger.info("使用 cookies.txt 进行下载")

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                logger.info(f"开始下载: {source}")
                info = ydl.extract_info(source, download=True)

                # 获取下载的文件路径
                title = info.get("title", "unknown")
                safe_title = FileManager.get_safe_filename(title)
                video_path = output_dir / f"{safe_title}.mp4"

                # 查找实际下载的文件
                downloaded_files = list(output_dir.glob(f"{safe_title}.*"))
                if downloaded_files:
                    video_path = downloaded_files[0]

                if not video_path.exists():
                    raise FileNotFoundError(f"下载的视频文件未找到: {video_path}")

                logger.info(f"下载完成: {video_path}")

                return {
                    "video_path": video_path,
                    "title": title,
                    "duration": info.get("duration", 0),
                    "source": source,
                }

        except Exception as e:
            logger.error(f"下载失败: {source} - {e}")
            raise
