"""本地文件加载器"""
from pathlib import Path
from typing import Dict, Any
import subprocess
from downloaders.base import BaseDownloader
from utils.logger import setup_logger

logger = setup_logger()


class LocalLoader(BaseDownloader):
    """本地视频文件加载器"""

    def download(self, source: str, output_dir: Path) -> Dict[str, Any]:
        """加载本地视频文件"""
        video_path = Path(source)

        if not video_path.exists():
            raise FileNotFoundError(f"本地视频文件不存在: {video_path}")

        if not video_path.is_file():
            raise ValueError(f"不是有效的文件: {video_path}")

        # 获取视频时长
        duration = self._get_duration(video_path)

        logger.info(f"加载本地视频: {video_path}")

        return {
            "video_path": video_path,
            "title": video_path.stem,
            "duration": duration,
            "source": str(video_path),
        }

    def _get_duration(self, video_path: Path) -> float:
        """使用 ffprobe 获取视频时长"""
        try:
            cmd = [
                "ffprobe",
                "-v", "error",
                "-show_entries", "format=duration",
                "-of", "default=noprint_wrappers=1:nokey=1",
                str(video_path)
            ]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            return float(result.stdout.strip())
        except Exception as e:
            logger.warning(f"无法获取视频时长: {e}")
            return 0.0
