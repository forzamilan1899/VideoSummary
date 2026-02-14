# VideoSummary 快速启动脚本（PowerShell）
# 使用方法：右键 -> 使用 PowerShell 运行

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "VideoSummary - 视频转文本工具" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 检查虚拟环境是否存在
if (-not (Test-Path "venv\Scripts\Activate.ps1")) {
    Write-Host "[错误] 虚拟环境不存在" -ForegroundColor Red
    Write-Host "请先运行: python -m venv venv"
    Write-Host "然后运行: .\venv\Scripts\Activate.ps1"
    Write-Host "最后运行: pip install -r requirements.txt"
    Read-Host "按回车键退出"
    exit 1
}

# 激活虚拟环境
& ".\venv\Scripts\Activate.ps1"

Write-Host "[信息] 虚拟环境已激活" -ForegroundColor Green
Write-Host ""

# 显示菜单
function Show-Menu {
    Write-Host "请选择操作：" -ForegroundColor Yellow
    Write-Host "1. 处理单个 YouTube/B站视频"
    Write-Host "2. 处理本地视频文件"
    Write-Host "3. 批量处理（从 urls.txt）"
    Write-Host "4. 运行环境检查"
    Write-Host "5. 退出"
    Write-Host ""
}

while ($true) {
    Show-Menu
    $choice = Read-Host "请输入选项 (1-5)"

    switch ($choice) {
        "1" {
            Write-Host ""
            $url = Read-Host "请输入视频 URL"
            Write-Host ""
            Write-Host "[信息] 开始处理..." -ForegroundColor Green
            python main.py --url "$url"
            Write-Host ""
            Read-Host "按回车键继续"
        }
        "2" {
            Write-Host ""
            $filepath = Read-Host "请输入本地视频文件路径"
            Write-Host ""
            Write-Host "[信息] 开始处理..." -ForegroundColor Green
            python main.py --local "$filepath"
            Write-Host ""
            Read-Host "按回车键继续"
        }
        "3" {
            Write-Host ""
            if (-not (Test-Path "urls.txt")) {
                Write-Host "[错误] urls.txt 文件不存在" -ForegroundColor Red
                Write-Host "请创建 urls.txt 文件并添加视频 URL（每行一个）"
                Read-Host "按回车键继续"
                continue
            }
            Write-Host "[信息] 开始批量处理..." -ForegroundColor Green
            python main.py --batch urls.txt
            Write-Host ""
            Read-Host "按回车键继续"
        }
        "4" {
            Write-Host ""
            Write-Host "[信息] 运行环境检查..." -ForegroundColor Green
            python check_env.py
            Write-Host ""
            Read-Host "按回车键继续"
        }
        "5" {
            Write-Host ""
            Write-Host "感谢使用 VideoSummary！" -ForegroundColor Cyan
            exit 0
        }
        default {
            Write-Host "[错误] 无效选项" -ForegroundColor Red
        }
    }
}
