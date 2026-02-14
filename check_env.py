"""环境检查脚本 - 验证 VideoSummary 运行环境"""
import sys
from pathlib import Path


def check_python_version():
    """检查 Python 版本"""
    print("🐍 检查 Python 版本...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 10:
        print(f"   ✅ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"   ❌ Python 版本过低: {version.major}.{version.minor}.{version.micro}")
        print(f"   需要 Python 3.10+")
        return False


def check_cuda():
    """检查 CUDA 可用性"""
    print("\n🎮 检查 CUDA...")
    try:
        import torch
        if torch.cuda.is_available():
            print(f"   ✅ CUDA 可用")
            print(f"   GPU: {torch.cuda.get_device_name(0)}")
            print(f"   显存: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.1f} GB")
            return True
        else:
            print(f"   ⚠️  CUDA 不可用（将使用 CPU，速度较慢）")
            return False
    except ImportError:
        print(f"   ❌ PyTorch 未安装")
        return False


def check_ffmpeg():
    """检查 ffmpeg"""
    print("\n🎬 检查 ffmpeg...")
    import subprocess
    try:
        result = subprocess.run(
            ["ffmpeg", "-version"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            version_line = result.stdout.split("\n")[0]
            print(f"   ✅ {version_line}")
            return True
        else:
            print(f"   ❌ ffmpeg 运行失败")
            return False
    except FileNotFoundError:
        print(f"   ❌ ffmpeg 未安装或未添加到 PATH")
        print(f"   请参考 INSTALL.md 安装 ffmpeg")
        return False
    except Exception as e:
        print(f"   ❌ 检查失败: {e}")
        return False


def check_dependencies():
    """检查 Python 依赖"""
    print("\n📦 检查 Python 依赖...")
    required_packages = {
        "faster_whisper": "faster-whisper",
        "yt_dlp": "yt-dlp",
        "ffmpeg": "ffmpeg-python",
        "rich": "rich",
        "click": "click",
        "pydantic": "pydantic",
        "yaml": "pyyaml",
    }

    all_ok = True
    for module_name, package_name in required_packages.items():
        try:
            __import__(module_name)
            print(f"   ✅ {package_name}")
        except ImportError:
            print(f"   ❌ {package_name} 未安装")
            all_ok = False

    return all_ok


def check_directories():
    """检查项目目录结构"""
    print("\n📁 检查项目结构...")
    required_dirs = ["downloaders", "processors", "formatters", "utils"]
    required_files = ["main.py", "config.py", "config.yaml", "requirements.txt"]

    all_ok = True
    for dir_name in required_dirs:
        if Path(dir_name).exists():
            print(f"   ✅ {dir_name}/")
        else:
            print(f"   ❌ {dir_name}/ 不存在")
            all_ok = False

    for file_name in required_files:
        if Path(file_name).exists():
            print(f"   ✅ {file_name}")
        else:
            print(f"   ❌ {file_name} 不存在")
            all_ok = False

    return all_ok


def main():
    """主函数"""
    print("=" * 60)
    print("VideoSummary 环境检查")
    print("=" * 60)

    results = {
        "Python 版本": check_python_version(),
        "CUDA": check_cuda(),
        "ffmpeg": check_ffmpeg(),
        "Python 依赖": check_dependencies(),
        "项目结构": check_directories(),
    }

    print("\n" + "=" * 60)
    print("检查结果汇总")
    print("=" * 60)

    for name, status in results.items():
        status_icon = "✅" if status else "❌"
        print(f"{status_icon} {name}")

    all_passed = all(results.values())

    if all_passed:
        print("\n🎉 所有检查通过！可以开始使用 VideoSummary")
        print("\n快速开始：")
        print("  python main.py --local your_video.mp4 --model small")
    else:
        print("\n⚠️  部分检查未通过，请参考 INSTALL.md 完成安装")

    print("=" * 60)


if __name__ == "__main__":
    main()
