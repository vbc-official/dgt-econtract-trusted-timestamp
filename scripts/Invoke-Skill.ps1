<#
.SYNOPSIS
PowerShell runner for standalone skill repository dgt-econtract-trusted-timestamp.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/dgt-econtract-trusted-timestamp'
)

$ErrorActionPreference = 'Stop'
$SkillId = '093'
$SkillSlug = 'dgt-econtract-trusted-timestamp'
$RepoUrl = 'https://github.com/vbc-official/dgt-econtract-trusted-timestamp.git'

$RequiredInputs = @(
    @{ Field = 'Loại hợp đồng cần số hóa'; Detail = 'Hợp đồng B2B, hợp đồng lao động, phụ lục thỏa thuận, biên bản nghiệm thu hay đơn đặt hàng.' },
    @{ Field = 'Đối tượng ký kết'; Detail = 'Doanh nghiệp (đã có USB Token/HSM) hay Cá nhân/Người lao động (dùng chữ ký số từ xa Remote Signing hoặc eKYC + OTP).' },
    @{ Field = 'Yêu cầu lưu trữ & chống chối bỏ'; Detail = 'Thời hạn lưu trữ (5-10 năm), nhu cầu gắn dấu thời gian (TSA) và xác thực qua CeCA của Bộ Công Thương.' },
    @{ Field = 'Hệ thống tích hợp hiện tại'; Detail = 'ERP, CRM, HRM hoặc cổng thông tin cần nhúng API ký hợp đồng điện tử.' }
)
$Checklist = @(
    'Ma trận lựa chọn loại chữ ký điện tử theo từng nhóm hợp đồng (B2B, B2C, Lao động).',
    'Kiến trúc kỹ thuật luồng ký eContract tích hợp Timestamp (TSA), PAdES-LTV và Audit Trail.',
    'Mẫu Điều khoản thỏa thuận giao kết hợp đồng điện tử đưa vào hợp đồng khung.',
    'Quy trình kiểm tra tính hợp lệ của file hợp đồng đã ký và trích xuất chứng cứ pháp lý.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Triển khai Hợp đồng điện tử và dịch vụ tin cậy theo Luật Giao dịch điện tử'
            Category = 'TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
