"""文件管理工具"""
from pathlib import Path
import shutil
from typing import List
from utils.logger import setup_logger

logger = setup_logger()


class FileManager:
    """文件管理器"""

    @staticmethod
    def cleanup_files(file_paths: List[Path], keep: bool = False):
        """清理文件"""
        if keep:
            return

        for file_path in file_paths:
            if file_path.exists():
                try:
                    if file_path.is_file():
                        file_path.unlink()
                        logger.debug(f"已删除文件: {file_path}")
                    elif file_path.is_dir():
                        shutil.rmtree(file_path)
                        logger.debug(f"已删除目录: {file_path}")
                except Exception as e:
                    logger.warning(f"删除文件失败 {file_path}: {e}")

    @staticmethod
    def get_safe_filename(title: str, max_length: int = 200) -> str:
        """生成安全的文件名"""
        # 移除不安全字符
        unsafe_chars = '<>:"/\\|?*'
        safe_title = "".join(c if c not in unsafe_chars else "_" for c in title)

        # 限制长度
        if len(safe_title) > max_length:
            safe_title = safe_title[:max_length]

        return safe_title.strip()

    @staticmethod
    def ensure_dir(dir_path: Path):
        """确保目录存在"""
        dir_path.mkdir(parents=True, exist_ok=True)
