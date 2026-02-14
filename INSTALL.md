# VideoSummary 安装指南

## 系统要求

- Windows 10/11
- Python 3.10 或更高版本
- NVIDIA GPU（推荐 RTX 3060Ti 或更高）
- 至少 8GB 显存（使用 large-v3 模型）

## 详细安装步骤

### 1. 安装 Python

1. 访问 https://www.python.org/downloads/
2. 下载 Python 3.10+ 安装包
3. 安装时勾选 "Add Python to PATH"
4. 验证安装：
   ```bash
   python --version
   ```

### 2. 安装 CUDA Toolkit（GPU 加速必需）

1. 检查 GPU 驱动版本：
   ```bash
   nvidia-smi
   ```

2. 访问 https://developer.nvidia.com/cuda-downloads
3. 下载并安装 CUDA Toolkit 11.8 或更高版本
4. 验证安装：
   ```bash
   nvcc --version
   ```

### 3. 安装 ffmpeg

#### 方法 1：使用 Chocolatey（推荐）

1. 安装 Chocolatey（如果未安装）：
   - 以管理员身份打开 PowerShell
   - 运行：
     ```powershell
     Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))
     ```

2. 安装 ffmpeg：
   ```bash
   choco install ffmpeg
   ```

#### 方法 2：手动安装

1. 访问 https://ffmpeg.org/download.html
2. 下载 Windows 版本（推荐 gyan.dev 构建）
3. 解压到 `C:\ffmpeg`
4. 添加到 PATH：
   - 右键"此电脑" → "属性" → "高级系统设置"
   - "环境变量" → 编辑 "Path"
   - 添加 `C:\ffmpeg\bin`
5. 重启命令行窗口
6. 验证：
   ```bash
   ffmpeg -version
   ```

### 4. 安装项目依赖

1. 克隆或下载项目到本地
2. 打开命令行，进入项目目录：
   ```bash
   cd E:\code\VideoSummary
   ```

3. 创建虚拟环境：
   ```bash
   python -m venv venv
   ```

4. 激活虚拟环境：
   - PowerShell:
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - CMD:
     ```cmd
     .\venv\Scripts\activate.bat
     ```

5. 升级 pip：
   ```bash
   python -m pip install --upgrade pip
   ```

6. 安装依赖（使用清华镜像加速）：
   ```bash
   pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
   ```

### 5. 首次运行测试

1. 测试本地视频处理（准备一个测试视频）：
   ```bash
   python main.py --local "path\to\test_video.mp4" --model small
   ```

2. 首次运行会自动下载 Whisper 模型（约 1-3GB），请耐心等待

3. 如果成功，会在 `output` 目录生成 `.txt` 和 `.json` 文件

## 常见安装问题

### 问题 1：pip 安装速度慢

**解决方案：** 使用国内镜像源

```bash
# 临时使用
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# 永久配置
pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
```

### 问题 2：CUDA 版本不匹配

**错误信息：** `RuntimeError: CUDA error: no kernel image is available`

**解决方案：**
1. 检查 CUDA 版本：`nvcc --version`
2. 确保 CUDA >= 11.8
3. 重新安装对应版本的 PyTorch：
   ```bash
   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
   ```

### 问题 3：faster-whisper 安装失败

**解决方案：**
1. 确保已安装 Visual C++ 构建工具
2. 下载并安装：https://visualstudio.microsoft.com/visual-cpp-build-tools/
3. 重新安装 faster-whisper

### 问题 4：PowerShell 执行策略限制

**错误信息：** `无法加载文件 xxx.ps1，因为在此系统上禁止运行脚本`

**解决方案：**
```powershell
# 临时允许（当前会话）
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

# 或使用 CMD 激活虚拟环境
.\venv\Scripts\activate.bat
```

### 问题 5：显存不足

**错误信息：** `CUDA out of memory`

**解决方案：**
1. 使用更小的模型：
   ```bash
   python main.py --url "..." --model medium
   ```
2. 或修改 `config.yaml`：
   ```yaml
   whisper:
     model: medium  # 或 small
     compute_type: int8  # 降低精度
   ```
3. 关闭其他占用 GPU 的程序

## 验证安装

运行以下命令验证所有组件：

```bash
# 1. Python 版本
python --version

# 2. CUDA 可用性
python -c "import torch; print(f'CUDA available: {torch.cuda.is_available()}')"

# 3. ffmpeg
ffmpeg -version

# 4. 项目依赖
pip list | findstr "faster-whisper yt-dlp rich"
```

全部通过后，即可开始使用 VideoSummary！

## 下一步

- 阅读 [README.md](README.md) 了解使用方法
- 编辑 `config.yaml` 自定义配置
- 准备 `urls.txt` 进行批量处理
