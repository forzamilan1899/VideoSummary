"""下载器抽象基类"""
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Dict, Any


class BaseDownloader(ABC):
    """下载器抽象基类"""

    @abstractmethod
    def download(self, source: str, output_dir: Path) -> Dict[str, Any]:
        """
        下载视频

        Args:
            source: 视频源（URL 或本地路径）
            output_dir: 输出目录

        Returns:
            包含视频信息的字典:
            {
                "video_path": Path,  # 视频文件路径
                "title": str,        # 视频标题
                "duration": float,   # 时长（秒）
                "source": str        # 原始来源
            }
        """
        pass
