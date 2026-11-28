@echo off
:: ----------------------------------------------------
:: Auto-request Administrator Privileges
:: ----------------------------------------------------
net session >nul 2>&1
if %errorLevel% neq 0 (
    powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
    exit /b
)

:: Launch embedded PowerShell in persistent process
:: Added "-Encoding UTF8" to prevent Chinese character mangling
powershell -NoProfile -ExecutionPolicy Bypass -Command "$script = (Get-Content '%~f0' -Encoding UTF8 -Raw) -replace '(?s).*?# --- POWERSHELL START ---',''; Invoke-Expression $script"
exit /b

# --- POWERSHELL START ---
$Host.UI.RawUI.WindowTitle = "Ethernet Adapter Quick Toggle"

# 1. Strictly detect physical Ethernet adapter (Excluding Bluetooth, Wi-Fi, Virtual, and VPN)
$nic = Get-NetAdapter | Where-Object {
    $_.HardwareInterface -eq $true -and
    $_.PhysicalMediaType -notlike '*Bluetooth*' -and
    $_.InterfaceDescription -notlike '*Bluetooth*' -and
    $_.Name -notlike '*Bluetooth*' -and
    $_.Name -notlike '*蓝牙*' -and
    $_.PhysicalMediaType -notlike '*802.11*' -and
    $_.InterfaceDescription -notlike '*Wireless*' -and
    $_.InterfaceDescription -notlike '*Wi-Fi*' -and
    $_.Name -notlike '*Wi-Fi*' -and
    $_.Name -notlike '*WLAN*' -and
    $_.Name -notlike '*无线*' -and
    $_.InterfaceDescription -notlike '*Virtual*' -and
    $_.InterfaceDescription -notlike '*VMware*' -and
    $_.InterfaceDescription -notlike '*Hyper-V*' -and
    $_.InterfaceDescription -notlike '*TAP*' -and
    $_.InterfaceDescription -notlike '*VPN*' -and
    ($_.PhysicalMediaType -eq '802.3' -or $_.InterfaceType -eq 6 -or $_.Name -like '*Ethernet*' -or $_.Name -like '*以太网*' -or $_.InterfaceDescription -match 'Gigabit|GbE|Ethernet|PCIe|Family Controller|I21|I22|RTL81')
} | Select-Object -First 1

if (-not $nic) {
    Write-Host "[ERROR] No physical Ethernet adapter found." -ForegroundColor Red
    Write-Host "Detected devices:"
    Get-NetAdapter | Format-Table Name, InterfaceDescription, Status, HardwareInterface
    Read-Host "Press ENTER to exit..."
    exit
}

$nicName = $nic.Name

# 2. Main Fast Loop
while ($true) {
    Clear-Host

    # Fetch fresh adapter state
    $currentNic = Get-NetAdapter -Name $nicName -ErrorAction SilentlyContinue
    if (-not $currentNic) {
        Write-Host "[ERROR] Adapter '$nicName' not found or disconnected." -ForegroundColor Red
        Read-Host "Press ENTER to exit..."
        break
    }

    # AdminStatus: 'Up' = Enabled, 'Down' = Disabled
    $isEnabled = ($currentNic.AdminStatus -eq "Up")

    Write-Host "=======================================================" -ForegroundColor Cyan
    Write-Host "       Ethernet Adapter Quick Toggle (Optimized)       " -ForegroundColor Cyan
    Write-Host "=======================================================" -ForegroundColor Cyan
    Write-Host " Adapter Name   : $nicName ($($currentNic.InterfaceDescription))"
    Write-Host " Admin Status   : $(if ($isEnabled) {'[ ENABLED ]'} else {'[ DISABLED ]'})" -ForegroundColor $(if ($isEnabled) {'Green'} else {'Red'})
    Write-Host " Link Status    : $($currentNic.Status)"
    Write-Host " Controls       : Press [ENTER] to Toggle | Press [Q] to Exit"
    Write-Host "======================================================="
    Write-Host ""

    # Flush input buffer
    while ([Console]::KeyAvailable) { [void][Console]::ReadKey($true) }

    $key = [Console]::ReadKey($true)
    if ($key.Key -eq 'Q') { break }
    if ($key.Key -ne 'Enter') { continue }

    if ($isEnabled) {
        Write-Host "[Action] Disabling Ethernet adapter ($nicName)..." -ForegroundColor Yellow
        netsh interface set interface name="$nicName" admin=disabled >$null 2>&1

        $timeout = 15
        while ((Get-NetAdapter -Name $nicName).AdminStatus -ne "Down" -and $timeout-- -gt 0) {
            Start-Sleep -Milliseconds 200
        }
    } else {
        Write-Host "[Action] Enabling Ethernet adapter ($nicName)..." -ForegroundColor Yellow
        netsh interface set interface name="$nicName" admin=enabled >$null 2>&1

        $timeout = 15
        while ((Get-NetAdapter -Name $nicName).AdminStatus -ne "Up" -and $timeout-- -gt 0) {
            Start-Sleep -Milliseconds 200
        }
    }
}