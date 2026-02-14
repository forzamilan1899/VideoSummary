"""音频提取器"""
from pathlib import Path
import ffmpeg
from utils.logger import setup_logger
from utils.file_manager import FileManager

logger = setup_logger()


class AudioExtractor:
    """音频提取器（使用 ffmpeg）"""

    @staticmethod
    def extract(video_path: Path, output_dir: Path) -> Path:
        """
        从视频中提取音频

        Args:
            video_path: 视频文件路径
            output_dir: 输出目录

        Returns:
            音频文件路径
        """
        FileManager.ensure_dir(output_dir)

        audio_path = output_dir / f"{video_path.stem}.wav"

        try:
            logger.info(f"提取音频: {video_path.name}")

            # 使用 ffmpeg 提取音频（16kHz 单声道，Whisper 推荐格式）
            stream = ffmpeg.input(str(video_path))
            stream = ffmpeg.output(stream, str(audio_path), acodec="pcm_s16le", ac=1, ar="16000")
            ffmpeg.run(stream, overwrite_output=True, quiet=True)

            logger.info(f"音频提取完成: {audio_path}")
            return audio_path

        except ffmpeg.Error as e:
            logger.error(f"音频提取失败: {e.stderr.decode() if e.stderr else str(e)}")
            raise
