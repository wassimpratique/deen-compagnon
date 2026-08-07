$ErrorActionPreference='Continue'
$ProgressPreference='SilentlyContinue'
$SDK="$env:USERPROFILE\Android\Sdk"
$sm="$SDK\cmdline-tools\latest\bin\sdkmanager.bat"
$env:JAVA_HOME = "C:\Program Files\Java\jdk-17"
$env:ANDROID_HOME = $SDK
$env:ANDROID_SDK_ROOT = $SDK

# --- Accepter les licences en ecrivant directement les fichiers de hash officiels ---
$lic = "$SDK\licenses"
New-Item -ItemType Directory -Force -Path $lic | Out-Null
$sdkLic = @(
  "8933bad161af4178b1185d1a37fbf41ea5269c55",
  "d56f5187479451eabf01fb78af6dfcb131a6481e",
  "24333f8a63b6825ea9c5514f83c2829b004d1fee"
) -join "`n"
[IO.File]::WriteAllText("$lic\android-sdk-license", "`n$sdkLic")
[IO.File]::WriteAllText("$lic\android-sdk-preview-license", "`n84831b9409646a918e30573bab4c9c91346d8abd")
[IO.File]::WriteAllText("$lic\android-sdk-arm-dbt-license", "`n859f317696f67ef3d7f30a50a5560e7834b43903")
Write-Host "Licences ecrites dans $lic"

Write-Host "=== Installation packages ==="
& $sm --sdk_root="$SDK" "platform-tools" "platforms;android-34" "build-tools;34.0.0"

Write-Host "=== Verif ==="
if (Test-Path "$SDK\platform-tools\adb.exe") { & "$SDK\platform-tools\adb.exe" version } else { Write-Host "adb ABSENT" }
if (Test-Path "$SDK\platforms\android-34") { Write-Host "ANDROID-34 OK" } else { Write-Host "android-34 ABSENT" }
if (Test-Path "$SDK\build-tools\34.0.0") { Write-Host "BUILD-TOOLS 34 OK" } else { Write-Host "build-tools ABSENT" }
Write-Host "=== INSTALL PACKAGES FINI ==="
