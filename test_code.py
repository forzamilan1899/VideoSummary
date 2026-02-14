"""快速测试脚本 - 验证代码基本功能（不需要实际运行）"""
import sys
from pathlib import Path

# 设置 UTF-8 输出（Windows 兼容）
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')


def test_imports():
    """测试所有模块是否可以正常导入"""
    print("🧪 测试模块导入...")

    try:
        # 测试配置模块
        from config import Config
        print("   ✅ config.Config")

        # 测试下载器模块
        from downloaders import BaseDownloader, YtdlpDownloader, LocalLoader
        print("   ✅ downloaders")

        # 测试处理器模块
        from processors import AudioExtractor, Transcriber
        print("   ✅ processors")

        # 测试格式化器模块
        from formatters import TextFormatter, JsonFormatter
        print("   ✅ formatters")

        # 测试工具模块
        from utils import setup_logger, FileManager, create_progress, console
        print("   ✅ utils")

        # 测试版本模块
        from version import __version__
        print(f"   ✅ version (v{__version__})")

        return True

    except ImportError as e:
        print(f"   ❌ 导入失败: {e}")
        return False


def test_config():
    """测试配置加载"""
    print("\n🧪 测试配置加载...")

    try:
        from config import Config

        # 测试默认配置
        config = Config()
        print(f"   ✅ 默认配置创建成功")
        print(f"      - Whisper 模型: {config.whisper.model}")
        print(f"      - 设备: {config.whisper.device}")
        print(f"      - 输出格式: {config.output.formats}")

        # 测试从文件加载
        config_file = Path("config.yaml")
        if config_file.exists():
            config = Config.load(config_file)
            print(f"   ✅ 从 config.yaml 加载成功")
        else:
            print(f"   ⚠️  config.yaml 不存在，使用默认配置")

        return True

    except Exception as e:
        print(f"   ❌ 配置测试失败: {e}")
        return False


def test_file_manager():
    """测试文件管理器"""
    print("\n🧪 测试文件管理器...")

    try:
        from utils import FileManager

        # 测试安全文件名生成
        unsafe_name = 'Test<>:"/\\|?*Video'
        safe_name = FileManager.get_safe_filename(unsafe_name)
        print(f"   ✅ 安全文件名: '{unsafe_name}' -> '{safe_name}'")

        # 测试目录创建
        test_dir = Path("workspace/test_dir")
        FileManager.ensure_dir(test_dir)
        if test_dir.exists():
            print(f"   ✅ 目录创建成功: {test_dir}")
            # 清理测试目录
            test_dir.rmdir()
        else:
            print(f"   ❌ 目录创建失败")
            return False

        return True

    except Exception as e:
        print(f"   ❌ 文件管理器测试失败: {e}")
        return False


def test_logger():
    """测试日志系统"""
    print("\n🧪 测试日志系统...")

    try:
        from utils import setup_logger

        logger = setup_logger("test_logger")
        logger.info("这是一条测试日志")
        print(f"   ✅ 日志系统初始化成功")

        return True

    except Exception as e:
        print(f"   ❌ 日志系统测试失败: {e}")
        return False


def test_version():
    """测试版本信息"""
    print("\n🧪 测试版本信息...")

    try:
        from version import __version__, print_version_info

        print(f"   ✅ 版本号: {__version__}")
        print("\n" + "=" * 60)
        print_version_info()
        print("=" * 60)

        return True

    except Exception as e:
        print(f"   ❌ 版本信息测试失败: {e}")
        return False


def main():
    """主测试函数"""
    print("=" * 60)
    print("VideoSummary 代码测试")
    print("=" * 60)
    print()

    tests = [
        ("模块导入", test_imports),
        ("配置加载", test_config),
        ("文件管理器", test_file_manager),
        ("日志系统", test_logger),
        ("版本信息", test_version),
    ]

    results = {}
    for name, test_func in tests:
        try:
            results[name] = test_func()
        except Exception as e:
            print(f"\n❌ {name} 测试异常: {e}")
            results[name] = False

    # 汇总结果
    print("\n" + "=" * 60)
    print("测试结果汇总")
    print("=" * 60)

    for name, passed in results.items():
        status = "✅ 通过" if passed else "❌ 失败"
        print(f"{status} - {name}")

    total = len(results)
    passed = sum(results.values())
    print(f"\n总计: {passed}/{total} 通过")

    if passed == total:
        print("\n🎉 所有测试通过！代码结构正确")
        return 0
    else:
        print("\n⚠️  部分测试失败，请检查代码")
        return 1


if __name__ == "__main__":
    sys.exit(main())
