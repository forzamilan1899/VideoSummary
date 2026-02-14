"""JSON 格式化器"""
from pathlib import Path
from typing import Dict, Any
import json
from utils.logger import setup_logger
from utils.file_manager import FileManager

logger = setup_logger()


class JsonFormatter:
    """JSON 格式化器"""

    @staticmethod
    def save(
        output_dir: Path,
        filename: str,
        transcription: Dict[str, Any],
        metadata: Dict[str, Any],
        encoding: str = "utf-8",
    ) -> Path:
        """
        保存为 JSON 格式

        Args:
            output_dir: 输出目录
            filename: 文件名（不含扩展名）
            transcription: 转录结果
            metadata: 元数据
            encoding: 文件编码

        Returns:
            输出文件路径
        """
        FileManager.ensure_dir(output_dir)

        output_path = output_dir / f"{filename}.json"

        try:
            data = {
                "metadata": metadata,
                "segments": transcription["segments"],
                "full_text": transcription["full_text"],
                "language": transcription.get("language", "unknown"),
            }

            with open(output_path, "w", encoding=encoding) as f:
                json.dump(data, f, ensure_ascii=False, indent=2)

            logger.info(f"JSON 文件已保存: {output_path}")
            return output_path

        except Exception as e:
            logger.error(f"保存 JSON 文件失败: {e}")
            raise
