"""语音识别器（使用 faster-whisper）"""
from pathlib import Path
from typing import List, Dict, Any
from faster_whisper import WhisperModel
from utils.logger import setup_logger
from utils.progress import console

logger = setup_logger()


class Transcriber:
    """语音识别器"""

    def __init__(
        self,
        model_size: str = "large-v3",
        device: str = "cuda",
        compute_type: str = "float16",
        vad_filter: bool = True,
        language: str = "zh",
    ):
        self.model_size = model_size
        self.device = device
        self.compute_type = compute_type
        self.vad_filter = vad_filter
        self.language = language
        self.model = None

    def load_model(self):
        """加载模型"""
        if self.model is None:
            logger.info(f"加载 Whisper 模型: {self.model_size} ({self.device}/{self.compute_type})")
            self.model = WhisperModel(
                self.model_size,
                device=self.device,
                compute_type=self.compute_type,
            )
            logger.info("模型加载完成")

    def transcribe(self, audio_path: Path) -> Dict[str, Any]:
        """
        转录音频

        Args:
            audio_path: 音频文件路径

        Returns:
            包含转录结果的字典:
            {
                "segments": List[Dict],  # 分段结果
                "full_text": str         # 完整文本
            }
        """
        self.load_model()

        logger.info(f"开始语音识别: {audio_path.name}")

        # 转录参数
        transcribe_options = {
            "language": self.language if self.language != "auto" else None,
            "vad_filter": self.vad_filter,
            "beam_size": 5,
        }

        segments_list = []
        full_text_parts = []

        try:
            segments, info = self.model.transcribe(str(audio_path), **transcribe_options)

            logger.info(f"检测到语言: {info.language} (概率: {info.language_probability:.2f})")

            for segment in segments:
                segment_dict = {
                    "start": segment.start,
                    "end": segment.end,
                    "text": segment.text.strip(),
                }
                segments_list.append(segment_dict)
                full_text_parts.append(segment.text.strip())

                # 实时显示识别内容
                console.print(f"[dim]{segment.start:.1f}s - {segment.end:.1f}s:[/dim] {segment.text.strip()}")

            full_text = "\n\n".join(full_text_parts)

            logger.info(f"识别完成，共 {len(segments_list)} 个片段")

            return {
                "segments": segments_list,
                "full_text": full_text,
                "language": info.language,
            }

        except Exception as e:
            logger.error(f"语音识别失败: {e}")
            raise

    def unload_model(self):
        """卸载模型，释放显存"""
        if self.model is not None:
            del self.model
            self.model = None

            # 如果使用 CUDA，清理显存
            if self.device == "cuda":
                try:
                    import torch
                    torch.cuda.empty_cache()
                    logger.debug("已释放 GPU 显存")
                except ImportError:
                    pass
