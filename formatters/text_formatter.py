"""纯文本格式化器"""
from pathlib import Path
from typing import Dict, Any
from utils.logger import setup_logger
from utils.file_manager import FileManager

logger = setup_logger()


class TextFormatter:
    """纯文本格式化器"""

    @staticmethod
    def save(
        output_dir: Path,
        filename: str,
        transcription: Dict[str, Any],
        metadata: Dict[str, Any],
        encoding: str = "utf-8",
    ) -> Path:
        """
        保存为纯文本格式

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

        output_path = output_dir / f"{filename}.txt"

        try:
            with open(output_path, "w", encoding=encoding) as f:
                # 写入元数据（注释形式）
                f.write(f"# 标题: {metadata.get('title', 'Unknown')}\n")
                f.write(f"# 来源: {metadata.get('source', 'Unknown')}\n")
                f.write(f"# 时长: {metadata.get('duration', 0):.1f} 秒\n")
                f.write(f"# 处理时间: {metadata.get('processed_at', 'Unknown')}\n")
                f.write("\n" + "=" * 80 + "\n\n")

                # 写入转录文本
                f.write(transcription["full_text"])

            logger.info(f"文本文件已保存: {output_path}")
            return output_path

        except Exception as e:
            logger.error(f"保存文本文件失败: {e}")
            raise
