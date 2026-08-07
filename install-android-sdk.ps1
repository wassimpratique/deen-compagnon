# Installe le Android SDK command-line tools + packages nécessaires au build Capacitor
$ErrorActionPreference = "Stop"

$SDK = "$env:USERPROFILE\Android\Sdk"
$CLT = "$SDK\cmdline-tools"
$TMP = "$env:TEMP\android-clt"
$ZIP = "$env:TEMP\cmdline-tools.zip"
$URL = "https://dl.google.com/android/repository/commandlinetools-win-11076708_latest.zip"

Write-Host "=== [1/5] Préparation dossiers ==="
New-Item -ItemType Directory -Force -Path $SDK | Out-Null
New-Item -ItemType Directory -Force -Path $CLT | Out-Null

Write-Host "=== [2/5] Téléchargement cmdline-tools (~150 Mo) ==="
Invoke-WebRequest -Uri $URL -OutFile $ZIP -UseBasicParsing
Write-Host "Téléchargé : $((Get-Item $ZIP).Length / 1MB) Mo"

Write-Host "=== [3/5] Extraction ==="
if (Test-Path $TMP) { Remove-Item -Recurse -Force $TMP }
Expand-Archive -Path $ZIP -DestinationPath $TMP -Force
# Le zip extrait un dossier 'cmdline-tools' -> on le renomme en 'latest'
if (Test-Path "$CLT\latest") { Remove-Item -Recurse -Force "$CLT\latest" }
Move-Item -Path "$TMP\cmdline-tools" -Destination "$CLT\latest"
Write-Host "Installé dans $CLT\latest"

# Résoudre JAVA_HOME depuis le java sur le PATH
$javaExe = (Get-Command java).Source
$env:JAVA_HOME = Split-Path (Split-Path $javaExe -Parent) -Parent
Write-Host "JAVA_HOME = $env:JAVA_HOME"

$env:ANDROID_HOME = $SDK
$sdkmanager = "$CLT\latest\bin\sdkmanager.bat"

Write-Host "=== [4/5] Acceptation des licences ==="
$yes = ("y`r`n" * 30)
$yes | & $sdkmanager --sdk_root="$SDK" --licenses

Write-Host "=== [5/5] Installation platform-tools + android-34 + build-tools ==="
& $sdkmanager --sdk_root="$SDK" "platform-tools" "platforms;android-34" "build-tools;34.0.0"

Write-Host "=== FINI ==="
Write-Host "ANDROID_HOME=$SDK"
& "$SDK\platform-tools\adb.exe" version
