# بناء وتحديث نسخة أندرويد المحلية (حاضر.apk) بضغطة واحدة
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$bdir = "$env:LOCALAPPDATA\hader-android-build"
$www  = "$bdir\www"

Write-Host "1/3 تحديث حزمة الويب (build_single.py)..." -ForegroundColor Cyan
Set-Location $root
python build_single.py

Write-Host "2/3 مزامنة الملفات مع مشروع Android..." -ForegroundColor Cyan
New-Item -ItemType Directory -Force -Path "$www\icons" | Out-Null
Copy-Item index.html, camera-scan.html, manifest.webmanifest, sw.js, version.json -Destination $www -Force
Copy-Item icons\* -Destination "$www\icons" -Force
Set-Location $bdir
npx cap copy android

Write-Host "3/3 بناء ملف حاضر.apk عبر Gradle..." -ForegroundColor Cyan
$env:ANDROID_HOME = "$env:LOCALAPPDATA\Android\Sdk"
Set-Location "$bdir\android"
.\gradlew.bat assembleDebug --no-daemon

$apkSrc = "$bdir\android\app\build\outputs\apk\debug\app-debug.apk"
$apkOut = Join-Path $root "حاضر.apk"
Copy-Item $apkSrc $apkOut -Force
Set-Location $root
Write-Host "تم إنشاء التطبيق بنجاح: $apkOut" -ForegroundColor Green
