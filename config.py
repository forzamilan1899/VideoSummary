"""配置管理模块"""
from pathlib import Path
from typing import List, Literal
from pydantic import BaseModel, Field
import yaml


class WhisperConfig(BaseModel):
    """Whisper 模型配置"""
    model: Literal["tiny", "base", "small", "medium", "large-v3"] = "large-v3"
    device: Literal["cuda", "cpu"] = "cuda"
    compute_type: Literal["float16", "int8", "float32"] = "float16"
    vad_filter: bool = True
    language: str = "zh"


class DownloadConfig(BaseModel):
    """下载配置"""
    max_retries: int = 3
    timeout: int = 300
    format: str = "bestvideo+bestaudio"


class OutputConfig(BaseModel):
    """输出配置"""
    formats: List[Literal["txt", "json"]] = ["txt", "json"]
    encoding: str = "utf-8"


class CleanupConfig(BaseModel):
    """清理策略配置"""
    delete_video: bool = True
    delete_audio: bool = True
    keep_output: bool = True


class Config(BaseModel):
    """主配置类"""
    workspace: Path = Path("./workspace")
    download_dir: Path = Path("./workspace/downloads")
    audio_dir: Path = Path("./workspace/audio")
    output_dir: Path = Path("./output")

    whisper: WhisperConfig = Field(default_factory=WhisperConfig)
    download: DownloadConfig = Field(default_factory=DownloadConfig)
    output: OutputConfig = Field(default_factory=OutputConfig)
    cleanup: CleanupConfig = Field(default_factory=CleanupConfig)

    @classmethod
    def load(cls, config_path: Path = Path("config.yaml")) -> "Config":
        """从 YAML 文件加载配置"""
        if not config_path.exists():
            # 使用默认配置
            return cls()

        with open(config_path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)

        return cls(**data)

    def ensure_dirs(self):
        """确保所有目录存在"""
        for dir_path in [self.workspace, self.download_dir, self.audio_dir, self.output_dir]:
            dir_path.mkdir(parents=True, exist_ok=True)
