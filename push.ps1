# 网络不稳时反复重试推送（成功即停）
# 用法：右键“使用 PowerShell 运行”，或在终端里  .\push.ps1
$ErrorActionPreference = "Continue"
Set-Location $PSScriptRoot
$env:GIT_TERMINAL_PROMPT = "1"
$env:GCM_INTERACTIVE = "auto"

$remote = "https://github.com/dongtanjiangzhi/ndt-ai-journey.git"
if (-not (git remote | Select-String -SimpleMatch "origin")) {
    git remote add origin $remote
} else {
    git remote set-url origin $remote
}

for ($i = 1; $i -le 10; $i++) {
    Write-Host "[$i/10] 正在推送……" -ForegroundColor Cyan
    git push -u origin main
    if ($LASTEXITCODE -eq 0) {
        Write-Host "推送成功。打开 https://github.com/dongtanjiangzhi/ndt-ai-journey 查看。" -ForegroundColor Green
        break
    }
    Write-Host "第 $i 次失败，10 秒后重试（如果弹出登录窗口，请完成授权）……" -ForegroundColor Yellow
    Start-Sleep -Seconds 10
}
