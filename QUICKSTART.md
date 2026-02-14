# VideoSummary 快速开始指南

## 🚀 5 分钟快速上手

### 第 1 步：安装 Python 依赖（2 分钟）

```bash
# 1. 创建虚拟环境
python -m venv venv

# 2. 激活虚拟环境（PowerShell）
.\venv\Scripts\Activate.ps1

# 如果遇到权限问题，使用 CMD：
# .\venv\Scripts\activate.bat

# 3. 安装依赖（使用清华镜像加速）
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 第 2 步：安装 ffmpeg（1 分钟）

**方法 1：使用 Chocolatey（推荐）**
```bash
choco install ffmpeg
```

**方法 2：手动安装**
1. 下载：https://ffmpeg.org/download.html
2. 解压到 `C:\ffmpeg`
3. 添加 `C:\ffmpeg\bin` 到系统 PATH

### 第 3 步：验证环境（30 秒）

```bash
python check_env.py
```

如果看到 "🎉 所有检查通过！"，说明环境配置成功。

### 第 4 步：开始使用（1 分钟）

**方法 1：使用启动脚本（最简单）**
```bash
# PowerShell
.\start.ps1

# CMD
start.bat
```

**方法 2：命令行（更灵活）**
```bash
# 处理 YouTube 视频
python main.py --url "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# 处理 B站视频
python main.py --url "https://www.bilibili.com/video/BV1xx411c7mD"

# 处理本地视频
python main.py --local "D:\videos\lecture.mp4"

# 批量处理（创建 urls.txt 文件，每行一个 URL）
python main.py --batch urls.txt
```

## 📝 常用命令

### 基本用法

```bash
# 单个视频（默认使用 large-v3 模型）
python main.py --url "视频URL"

# 使用更小的模型（更快，但准确率稍低）
python main.py --url "视频URL" --model medium

# 保留下载的视频（不删除）
python main.py --url "视频URL" --keep-video

# 查看版本信息
python main.py --version

# 查看帮助
python main.py --help
```

### 批量处理

1. 创建 `urls.txt` 文件：
```
https://www.youtube.com/watch?v=xxx
https://www.bilibili.com/video/BV1xx411c7mD
# 这是注释
https://www.youtube.com/watch?v=yyy
```

2. 运行批量处理：
```bash
python main.py --batch urls.txt
```

### 本地视频处理

```bash
# 单个文件
python main.py --local "video.mp4"

# 指定完整路径
python main.py --local "D:\videos\lecture.mp4"
```

## ⚙️ 配置调整

编辑 `config.yaml` 自定义配置：

```yaml
# 修改模型大小（默认 large-v3）
whisper:
  model: medium  # 可选：tiny/base/small/medium/large-v3

# 使用 CPU（如果没有 GPU）
whisper:
  device: cpu

# 只输出文本格式（不生成 JSON）
output:
  formats: [txt]

# 保留下载的视频
cleanup:
  delete_video: false
```

## 📂 输出文件位置

处理完成后，文件会保存在 `output/` 目录：

```
output/
├── 视频标题.txt      # 纯文本（喂给大模型）
└── 视频标题.json     # JSON 格式（保留时间戳）
```

## 🔍 常见问题

### 问题 1：B站视频下载失败

**解决方案：** 导出浏览器 cookies

1. 安装浏览器扩展 "Get cookies.txt"
2. 登录 B站
3. 导出 cookies 到项目根目录（命名为 `cookies.txt`）
4. 重新运行

### 问题 2：GPU 显存不足

**解决方案：** 使用更小的模型

```bash
# 方法 1：命令行指定
python main.py --url "..." --model medium

# 方法 2：修改 config.yaml
whisper:
  model: medium  # 或 small
```

### 问题 3：ffmpeg 未找到

**解决方案：** 确保 ffmpeg 在 PATH 中

```bash
# 测试 ffmpeg
ffmpeg -version

# 如果失败，重新安装并添加到 PATH
```

### 问题 4：处理速度慢

**优化建议：**

1. 使用 GPU（比 CPU 快 10 倍以上）
2. 使用更小的模型（medium 比 large-v3 快 2 倍）
3. 启用 VAD 过滤（跳过静音，默认已启用）

```yaml
whisper:
  model: medium        # 更快的模型
  device: cuda         # 使用 GPU
  vad_filter: true     # 启用 VAD
```

## 📊 性能参考（RTX 3060Ti）

| 模型 | 1小时视频耗时 | 中文准确率 | 推荐场景 |
|------|-------------|-----------|---------|
| small | ~7分钟 | ⭐⭐⭐⭐ | 快速处理 |
| medium | ~15分钟 | ⭐⭐⭐⭐⭐ | 英文内容 |
| large-v3 | ~20-30分钟 | ⭐⭐⭐⭐⭐ | **中文首选** |

## 💡 使用技巧

### 技巧 1：批量处理时使用更小的模型

```bash
python main.py --batch urls.txt --model medium
```

### 技巧 2：处理长视频时保留视频文件

```bash
python main.py --url "..." --keep-video
```

这样如果识别失败，可以重新处理而不用重新下载。

### 技巧 3：使用自定义配置文件

```bash
# 创建自定义配置
cp config.yaml my_config.yaml

# 编辑 my_config.yaml

# 使用自定义配置
python main.py --url "..." --config my_config.yaml
```

### 技巧 4：查看实时识别内容

程序运行时会实时显示识别的文本内容，方便监控进度和质量。

## 🎯 下一步

1. **阅读完整文档**
   - [README.md](README.md) - 完整使用指南
   - [INSTALL.md](INSTALL.md) - 详细安装说明

2. **查看示例代码**
   - [examples.py](examples.py) - 代码使用示例

3. **自定义配置**
   - 编辑 `config.yaml` 调整参数

4. **开始处理视频**
   - 准备 URL 列表或本地视频
   - 运行程序，等待结果

## 📞 获取帮助

- 查看文档：`README.md`、`INSTALL.md`
- 运行环境检查：`python check_env.py`
- 查看命令帮助：`python main.py --help`

---

**祝你使用愉快！🎉**
