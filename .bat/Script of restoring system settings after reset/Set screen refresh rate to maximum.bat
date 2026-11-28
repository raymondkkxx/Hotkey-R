@echo off
setlocal
title Display Refresh Rate Optimizer

powershell.exe -NoProfile -ExecutionPolicy Bypass -Command ^
  "$f='%~f0'; $lines=[IO.File]::ReadAllLines($f); $idx=[Array]::IndexOf($lines,':::POWERSHELL_START:::'); if($idx -ge 0){ Invoke-Expression (($lines[($idx+1)..($lines.Length-1)]) -join [Environment]::NewLine) }"

echo.
echo ================================================================
echo  All operations completed.
echo ================================================================
echo.
set /p "=Press [Enter] to exit..."
exit /b

:::POWERSHELL_START:::
Add-Type -TypeDefinition @'
using System;
using System.Runtime.InteropServices;

[StructLayout(LayoutKind.Sequential, CharSet = CharSet.Unicode)]
public struct DEVMODEW {
    [MarshalAs(UnmanagedType.ByValTStr, SizeConst = 32)] public string dmDeviceName;
    public ushort dmSpecVersion;
    public ushort dmDriverVersion;
    public ushort dmSize;
    public ushort dmDriverExtra;
    public uint dmFields;
    public int dmPositionX;
    public int dmPositionY;
    public uint dmDisplayOrientation;
    public uint dmDisplayFixedOutput;
    public short dmColor;
    public short dmDuplex;
    public short dmYResolution;
    public short dmTTOption;
    public short dmCollate;
    [MarshalAs(UnmanagedType.ByValTStr, SizeConst = 32)] public string dmFormName;
    public ushort dmLogPixels;
    public uint dmBitsPerPel;
    public uint dmPelsWidth;
    public uint dmPelsHeight;
    public uint dmDisplayFlags;
    public uint dmDisplayFrequency;
    public uint dmICMMethod;
    public uint dmICMIntent;
    public uint dmMediaType;
    public uint dmDitherType;
    public uint dmReserved1;
    public uint dmReserved2;
    public uint dmPanningWidth;
    public uint dmPanningHeight;
}

[StructLayout(LayoutKind.Sequential, CharSet = CharSet.Unicode)]
public struct DISPLAY_DEVICEW {
    public uint cb;
    [MarshalAs(UnmanagedType.ByValTStr, SizeConst = 32)] public string DeviceName;
    [MarshalAs(UnmanagedType.ByValTStr, SizeConst = 128)] public string DeviceString;
    public uint StateFlags;
    [MarshalAs(UnmanagedType.ByValTStr, SizeConst = 128)] public string DeviceID;
    [MarshalAs(UnmanagedType.ByValTStr, SizeConst = 128)] public string DeviceKey;
}

public class DisplayManager {
    [DllImport("user32.dll", EntryPoint = "EnumDisplayDevicesW", CharSet = CharSet.Unicode)]
    public static extern bool EnumAdapters(IntPtr lpDevice, uint iDevNum, ref DISPLAY_DEVICEW lpDisplayDevice, uint dwFlags);

    [DllImport("user32.dll", EntryPoint = "EnumDisplayDevicesW", CharSet = CharSet.Unicode)]
    public static extern bool EnumMonitors(string lpDevice, uint iDevNum, ref DISPLAY_DEVICEW lpDisplayDevice, uint dwFlags);

    [DllImport("user32.dll", EntryPoint = "EnumDisplaySettingsExW", CharSet = CharSet.Unicode)]
    public static extern bool EnumDisplaySettingsEx(string lpszDeviceName, int iModeNum, ref DEVMODEW lpDevMode, uint dwFlags);

    [DllImport("user32.dll", EntryPoint = "ChangeDisplaySettingsExW", CharSet = CharSet.Unicode)]
    public static extern int ChangeDisplaySettingsEx(string lpszDeviceName, ref DEVMODEW lpDevMode, IntPtr hwnd, uint dwflags, IntPtr lParam);
}
'@

$CDS_UPDATEREGISTRY = 0x00000001
$DM_DISPLAYFREQUENCY = 0x00400000

# Discover all active displays
$targets = [System.Collections.Generic.List[psobject]]::new()
$adapterIndex = 0

while ($true) {
    $adapter = New-Object DISPLAY_DEVICEW
    $adapter.cb = [System.Runtime.InteropServices.Marshal]::SizeOf($adapter)
    if (-not [DisplayManager]::EnumAdapters([IntPtr]::Zero, $adapterIndex, [ref]$adapter, 0)) { break }

    if (($adapter.StateFlags -band 1) -ne 0) {
        $friendlyName = $adapter.DeviceString
        $mon = New-Object DISPLAY_DEVICEW
        $mon.cb = [System.Runtime.InteropServices.Marshal]::SizeOf($mon)
        if ([DisplayManager]::EnumMonitors($adapter.DeviceName, 0, [ref]$mon, 0)) {
            if (-not [string]::IsNullOrWhiteSpace($mon.DeviceString)) {
                $friendlyName = $mon.DeviceString
            }
        }
        $targets.Add([PSCustomObject]@{
            DeviceName   = $adapter.DeviceName
            FriendlyName = $friendlyName
        })
    }
    $adapterIndex++
}

# Fallback scan if adapter query returns empty
if ($targets.Count -eq 0) {
    1..16 | ForEach-Object {
        $devName = "\\.\DISPLAY$_"
        $chkMode = New-Object DEVMODEW
        $chkMode.dmSize = [System.Runtime.InteropServices.Marshal]::SizeOf($chkMode)
        if ([DisplayManager]::EnumDisplaySettingsEx($devName, -1, [ref]$chkMode, 0)) {
            $friendly = "Display $_"
            $mon = New-Object DISPLAY_DEVICEW
            $mon.cb = [System.Runtime.InteropServices.Marshal]::SizeOf($mon)
            if ([DisplayManager]::EnumMonitors($devName, 0, [ref]$mon, 0)) {
                if (-not [string]::IsNullOrWhiteSpace($mon.DeviceString)) {
                    $friendly = $mon.DeviceString
                }
            }
            $targets.Add([PSCustomObject]@{
                DeviceName   = $devName
                FriendlyName = $friendly
            })
        }
    }
}

Write-Host "================================================================" -ForegroundColor Cyan
Write-Host " Step 1: Scanning Displays & Applying Maximum Refresh Rates" -ForegroundColor Cyan
Write-Host "================================================================" -ForegroundColor Cyan
Write-Host ""

$count = 0
foreach ($t in $targets) {
    $count++
    $curMode = New-Object DEVMODEW
    $curMode.dmSize = [System.Runtime.InteropServices.Marshal]::SizeOf($curMode)
    
    if ([DisplayManager]::EnumDisplaySettingsEx($t.DeviceName, -1, [ref]$curMode, 0)) {
        Write-Host "[$count] $($t.FriendlyName) ($($t.DeviceName))" -ForegroundColor Cyan
        Write-Host "  Current Resolution  : $($curMode.dmPelsWidth) x $($curMode.dmPelsHeight)"
        Write-Host "  Current Rate        : $($curMode.dmDisplayFrequency) Hz"

        $w = $curMode.dmPelsWidth
        $h = $curMode.dmPelsHeight
        $hzSet = [System.Collections.Generic.HashSet[int]]::new()

        # Query all mode flags: 6 = RAW | ROTATED, 4 = ROTATED, 2 = RAW, 0 = STANDARD
        foreach ($flag in @(6, 4, 2, 0)) {
            $mIdx = 0
            $m = New-Object DEVMODEW
            $m.dmSize = [System.Runtime.InteropServices.Marshal]::SizeOf($m)
            while ([DisplayManager]::EnumDisplaySettingsEx($t.DeviceName, $mIdx, [ref]$m, $flag)) {
                if (($m.dmPelsWidth -eq $w -and $m.dmPelsHeight -eq $h) -or ($m.dmPelsWidth -eq $h -and $m.dmPelsHeight -eq $w)) {
                    if ($m.dmDisplayFrequency -gt 0) {
                        [void]$hzSet.Add([int]$m.dmDisplayFrequency)
                    }
                }
                $mIdx++
                $m = New-Object DEVMODEW
                $m.dmSize = [System.Runtime.InteropServices.Marshal]::SizeOf($m)
            }
        }

        $sortedHz = @($hzSet | Sort-Object)
        Write-Host "  Supported Rates     : $([string]::Join(' Hz, ', $sortedHz)) Hz" -ForegroundColor Gray

        $maxHz = ($sortedHz | Measure-Object -Maximum).Maximum
        if ($maxHz -gt $curMode.dmDisplayFrequency) {
            Write-Host "  Setting Highest Hz  : $maxHz Hz" -ForegroundColor Yellow
            $targetMode = $curMode
            $targetMode.dmDisplayFrequency = $maxHz
            $targetMode.dmFields = $curMode.dmFields -bor $DM_DISPLAYFREQUENCY
            $targetMode.dmSize = [System.Runtime.InteropServices.Marshal]::SizeOf($targetMode)

            $res = [DisplayManager]::ChangeDisplaySettingsEx($t.DeviceName, [ref]$targetMode, [IntPtr]::Zero, $CDS_UPDATEREGISTRY, [IntPtr]::Zero)
            if ($res -eq 0) {
                Write-Host "  Action Result       : SUCCESS (Applied & Saved)" -ForegroundColor Green
            } else {
                $retryRes = [DisplayManager]::ChangeDisplaySettingsEx($t.DeviceName, [ref]$targetMode, [IntPtr]::Zero, 0, [IntPtr]::Zero)
                if ($retryRes -eq 0) {
                    Write-Host "  Action Result       : SUCCESS (Dynamic Mode Applied)" -ForegroundColor Green
                } else {
                    Write-Host "  Action Result       : FAILED (Error Code: $res)" -ForegroundColor Red
                }
            }
        } else {
            Write-Host "  Action Result       : ALREADY MAXIMUM ($($curMode.dmDisplayFrequency) Hz)" -ForegroundColor Green
        }
        Write-Host ""
    }
}

Start-Sleep -Milliseconds 800

Write-Host "================================================================" -ForegroundColor Cyan
Write-Host " Step 2: Real-time Live Display Status Verification" -ForegroundColor Cyan
Write-Host "================================================================" -ForegroundColor Cyan
Write-Host ""

$verifyCount = 0
foreach ($t in $targets) {
    $verifyCount++
    $liveMode = New-Object DEVMODEW
    $liveMode.dmSize = [System.Runtime.InteropServices.Marshal]::SizeOf($liveMode)

    if ([DisplayManager]::EnumDisplaySettingsEx($t.DeviceName, -1, [ref]$liveMode, 0)) {
        Write-Host "[Verified Display #$verifyCount] $($t.FriendlyName)" -ForegroundColor Green
        Write-Host "  Port ID             : $($t.DeviceName)" -ForegroundColor Gray
        Write-Host "  Active Resolution   : $($liveMode.dmPelsWidth) x $($liveMode.dmPelsHeight)" -ForegroundColor White
        Write-Host "  Live Refresh Rate   : $($liveMode.dmDisplayFrequency) Hz" -ForegroundColor Yellow
        Write-Host "  Color Depth         : $($liveMode.dmBitsPerPel)-bit" -ForegroundColor White
        Write-Host ""
    }
}