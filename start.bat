@echo off
REM VideoSummary 快速启动脚本（Windows CMD）
REM 使用方法：双击运行或在命令行中执行

echo ========================================
echo VideoSummary - 视频转文本工具
echo ========================================
echo.

REM 检查虚拟环境是否存在
if not exist "venv\Scripts\activate.bat" (
    echo [错误] 虚拟环境不存在
    echo 请先运行: python -m venv venv
    echo 然后运行: .\venv\Scripts\activate.bat
    echo 最后运行: pip install -r requirements.txt
    pause
    exit /b 1
)

REM 激活虚拟环境
call venv\Scripts\activate.bat

echo [信息] 虚拟环境已激活
echo.

REM 显示菜单
:menu
echo 请选择操作：
echo 1. 处理单个 YouTube/B站视频
echo 2. 处理本地视频文件
echo 3. 批量处理（从 urls.txt）
echo 4. 运行环境检查
echo 5. 退出
echo.

set /p choice="请输入选项 (1-5): "

if "%choice%"=="1" goto single_url
if "%choice%"=="2" goto local_file
if "%choice%"=="3" goto batch
if "%choice%"=="4" goto check_env
if "%choice%"=="5" goto end
echo [错误] 无效选项
goto menu

:single_url
echo.
set /p url="请输入视频 URL: "
echo.
echo [信息] 开始处理...
python main.py --url "%url%"
echo.
pause
goto menu

:local_file
echo.
set /p filepath="请输入本地视频文件路径: "
echo.
echo [信息] 开始处理...
python main.py --local "%filepath%"
echo.
pause
goto menu

:batch
echo.
if not exist "urls.txt" (
    echo [错误] urls.txt 文件不存在
    echo 请创建 urls.txt 文件并添加视频 URL（每行一个）
    pause
    goto menu
)
echo [信息] 开始批量处理...
python main.py --batch urls.txt
echo.
pause
goto menu

:check_env
echo.
echo [信息] 运行环境检查...
python check_env.py
echo.
pause
goto menu

:end
echo.
echo 感谢使用 VideoSummary！
pause
