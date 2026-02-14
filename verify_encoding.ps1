# 编码修复验证脚本
# 用于验证 PowerShell 和文件编码配置是否正确

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "编码配置验证脚本" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 1. 检查 PowerShell 编码设置
Write-Host "1. 检查 PowerShell 编码设置..." -ForegroundColor Yellow
Write-Host "   输出编码: $([Console]::OutputEncoding.EncodingName)" -ForegroundColor Green
Write-Host "   代码页: $(chcp | Out-String)" -ForegroundColor Green
Write-Host ""

# 2. 测试读取 UTF-8 文件
Write-Host "2. 测试读取 README.md 文件（前 5 行）..." -ForegroundColor Yellow
try {
    $content = Get-Content .\README.md -Head 5 -Encoding UTF8
    $content | ForEach-Object { Write-Host "   $_" -ForegroundColor Green }
    Write-Host ""
    Write-Host "   ✓ 如果上面显示的中文正常，说明 PowerShell 编码配置成功！" -ForegroundColor Green
} catch {
    Write-Host "   ✗ 读取文件失败: $_" -ForegroundColor Red
}
Write-Host ""

# 3. 检查 VS Code 配置
Write-Host "3. 检查 VS Code 配置文件..." -ForegroundColor Yellow
if (Test-Path ".\.vscode\settings.json") {
    Write-Host "   ✓ .vscode/settings.json 存在" -ForegroundColor Green
    $vscodeConfig = Get-Content ".\.vscode\settings.json" -Raw -Encoding UTF8
    if ($vscodeConfig -match '"files.encoding":\s*"utf8"') {
        Write-Host "   ✓ VS Code 编码配置正确（UTF-8）" -ForegroundColor Green
    } else {
        Write-Host "   ✗ VS Code 编码配置可能有问题" -ForegroundColor Red
    }
} else {
    Write-Host "   ✗ .vscode/settings.json 不存在" -ForegroundColor Red
}
Write-Host ""

# 4. 检查 PowerShell Profile
Write-Host "4. 检查 PowerShell Profile 配置..." -ForegroundColor Yellow
$profilePath = $PROFILE
if (Test-Path $profilePath) {
    Write-Host "   ✓ PowerShell Profile 存在: $profilePath" -ForegroundColor Green
    $profileContent = Get-Content $profilePath -Raw -Encoding UTF8
    if ($profileContent -match 'UTF-8|utf8|65001') {
        Write-Host "   ✓ PowerShell Profile 包含 UTF-8 编码设置" -ForegroundColor Green
    } else {
        Write-Host "   ✗ PowerShell Profile 可能缺少 UTF-8 编码设置" -ForegroundColor Red
    }
} else {
    Write-Host "   ✗ PowerShell Profile 不存在: $profilePath" -ForegroundColor Red
}
Write-Host ""

# 5. 测试中文字符显示
Write-Host "5. 测试中文字符显示..." -ForegroundColor Yellow
$testString = "视频转文本工具 - VideoSummary"
Write-Host "   测试字符串: $testString" -ForegroundColor Green
Write-Host "   ✓ 如果上面的中文显示正常，说明编码配置成功！" -ForegroundColor Green
Write-Host ""

# 总结
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "验证完成！" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "如果仍然看到乱码，请执行以下操作：" -ForegroundColor Yellow
Write-Host "1. 关闭并重新打开 PowerShell" -ForegroundColor White
Write-Host "2. 在 VS Code 中按 F1，输入 'Reload Window' 并回车" -ForegroundColor White
Write-Host "3. 在 VS Code 中打开文件，点击右下角编码标识，选择 'Reopen with Encoding' -> 'UTF-8'" -ForegroundColor White
Write-Host ""
