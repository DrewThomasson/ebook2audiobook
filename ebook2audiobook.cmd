@echo off
setlocal EnableExtensions DisableDelayedExpansion

set "SAFE_USERPROFILE=%USERPROFILE%"
set "SAFE_SCRIPT_DIR=%~dp0"
if "%SAFE_SCRIPT_DIR:~-1%"=="\" set "SAFE_SCRIPT_DIR=%SAFE_SCRIPT_DIR:~0,-1%"

:: Force UTF-8 for CMD
chcp 65001 >nul

:: Prefer PowerShell 7, fallback to Windows PowerShell 5.1
set "PS_EXE=pwsh"
where.exe /Q pwsh >nul 2>&1 || set "PS_EXE=powershell"

:: One canonical set of flags for every PowerShell call in this script
set "PS_ARGS=-NoLogo -NoProfile -NonInteractive -ExecutionPolicy Bypass"

:: Detect Constrained Language Mode (corporate lockdown)
"%PS_EXE%" %PS_ARGS% -Command "if ($ExecutionContext.SessionState.LanguageMode -ne 'FullLanguage') { exit 99 }"
if errorlevel 99 (
	echo ERROR: PowerShell Constrained Language Mode detected. This environment is not supported.
	goto :failed
)

:: Ensure PS output encoding is UTF-8 for this session (non-persistent)
"%PS_EXE%" %PS_ARGS% -Command "[Console]::OutputEncoding=[System.Text.Encoding]::UTF8" >nul 2>&1

:: Enable ANSI VT mode
reg query HKCU\Console /v VirtualTerminalLevel >nul 2>&1
if errorlevel 1 (
	reg add HKCU\Console /v VirtualTerminalLevel /t REG_DWORD /d 1 /f >nul
)

:: Real ESC byte via PowerShell (RELIABLE)
for /f "delims=" %%e in ('
	cmd /c ""%PS_EXE%" %PS_ARGS% -Command "[char]27""
') do set "ESC=%%e"

:: Capture all arguments into ARGS. No quotes around the assignment: they would pair with the ones of a quoted argument
:: and leave its text bare, an ampersand in --text would then start a command
set ARGS=%*
set "NATIVE=native"
set "BUILD_DOCKER=build_docker"
set "FULL_DOCKER=full_docker"
set "SCRIPT_MODE=%NATIVE%"
set "APP_NAME=ebook2audiobook"
set /p APP_VERSION=<"%SAFE_SCRIPT_DIR%\VERSION.txt"
set "APP_FILE=%APP_NAME%.cmd"
set "OS_LANG="
for /f "skip=1 tokens=3" %%A in ('reg query "HKCU\Control Panel\International" /v LocaleName 2^>nul') do set "OS_LANG=%%A"
if defined OS_LANG set "OS_LANG=%OS_LANG:~0,2%"
if not defined OS_LANG set "OS_LANG=en"
set "TEST_HOST=127.0.0.1"
set "TEST_PORT=7860"
set "ICON_PATH=%SAFE_SCRIPT_DIR%\tools\icons\windows\appIcon.ico"
set "STARTMENU_DIR=%APPDATA%\Microsoft\Windows\Start Menu\Programs\%APP_NAME%"
set "STARTMENU_LNK=%STARTMENU_DIR%\%APP_NAME%.lnk"
set "DESKTOP_LNK=%SAFE_USERPROFILE%\Desktop\%APP_NAME%.lnk"
set "ARCH=%PROCESSOR_ARCHITECTURE%" & if defined PROCESSOR_ARCHITEW6432 set "ARCH=%PROCESSOR_ARCHITEW6432%"
if /i "%ARCH%"=="ARM64" (set "PYTHON_ARCH=arm64") else if /i "%ARCH%"=="AMD64" (set "PYTHON_ARCH=amd64")
set "MIN_PYTHON_VERSION=3.10"
set "MAX_PYTHON_VERSION=3.12"
set "PYTHON_VERSION=3.12"
set "PYTHON_SCOOP=python%PYTHON_VERSION:.=%"
set "PYTHON_ENV=python_env"
set "PY_CMD=python"
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"
set "CURRENT_ENV="
:: tesseract-ocr-[lang] and calibre are hardcoded in Dockerfile
set "DOCKER_PROGRAMS=curl ffmpeg mediainfo nodejs espeak-ng sox tesseract-ocr"
set "DOCKER_CALIBRE_INSTALLER_URL=https://download.calibre-ebook.com/linux-installer.sh"
set "DOCKER_WSL_CONTAINER=Debian"
set "DOCKER_FIX_SCRIPT=dpf.ps1"
set "DOCKER_MODE="
set "DOCKER_IMG_NAME=athomasson2/%APP_NAME%"
set "DOCKER_DEVICE_STR="
set "DOCKER_RETRIES=0"
set "DEVICE_INFO_STR="
set "TMP=%SAFE_SCRIPT_DIR%\run"
set "TEMP=%SAFE_SCRIPT_DIR%\run"
if not exist "%TMP%" mkdir "%TMP%" >nul 2>&1
set "UV_INSTALL_DIR=%SAFE_USERPROFILE%\.local\bin"
set "UV_INSTALLER_PS1=https://astral.sh/uv/install.ps1"
set "UV_CACHE_DIR=%SCRIPT_DIR%\.uv_cache"
set "UV_LINK_MODE=copy"
set "SCOOP_BUCKETS_URL=https://github.com/hu3rror/scoop-muggle.git"
set "SCOOP_HOME=%SAFE_USERPROFILE%\scoop"
set "SCOOP_SHIMS=%SCOOP_HOME%\shims"
set "SCOOP_APPS=%SCOOP_HOME%\apps"
set "PHONEMIZER_ESPEAK_PATH=%SCOOP_SHIMS%\espeak-ng.exe"
set "ESPEAK_DATA_PATH=%SCOOP_HOME%\apps\espeak-ng\current\espeak-ng-data"
set "PHONEMIZER_ESPEAK_LIBRARY=%SCOOP_HOME%\apps\espeak-ng\current\libespeak-ng.dll"
set "NODE_PATH=%SCOOP_HOME%\apps\nodejs\current"
set "TESSDATA_PREFIX=%SAFE_SCRIPT_DIR%\models\tessdata"
set "TESSDATA_BASE_URL=https://github.com/tesseract-ocr/tessdata_best/raw/main"
:: on windows arm64 the main bucket only ships amd64 builds of ffmpeg/ffmpeg-shared (emulated)
:: and scoop fails to even extract them there (null 7zip path) -> ffmpeg-shared-nightly from the
:: versions bucket provides native winarm64 builds (BtbN FFmpeg-Builds) with the DLLs torchcodec
:: loads. ffmpeg-nightly is the static one (-gpl.zip, no DLLs)
call :resolve_ffmpeg_variant
:: after resolve_ffmpeg_variant, which sets FFMPEG_PKG: before it ffmpeg was missing from the list, never installed
set "HOST_PROGRAMS=cmake rustup calibre %FFMPEG_PKG% mediainfo nodejs espeak-ng sox tesseract"
set "PATH=%UV_INSTALL_DIR%;%SCOOP_SHIMS%;%SCOOP_APPS%;%NODE_PATH%;%FFMPEG_BIN%;%PATH%"
set "INSTALLED_LOG=%SAFE_SCRIPT_DIR%\.installed"
set "UNINSTALLER=%SAFE_SCRIPT_DIR%\uninstall.cmd"
set "BROWSER_HELPER=%SAFE_SCRIPT_DIR%\.bh.ps1"
set "WSL_VERSION="
set "DOCKER_IN_WSL=0"
set "DOCKER_DESKTOP=0"
set "PODMAN_DESKTOP=0"

IF NOT DEFINED DEVICE_TAG SET "DEVICE_TAG="

set "missing_prog_array="

:: Refresh environment variables (append registry Path to current PATH)
for /f "tokens=2,*" %%A in ('reg query "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment" /v Path') do (
	set "PATH=%%B;%PATH%"
)

if "%ARCH%"=="X86" (
	echo %ESC%[31m=============== Error: 32-bit architecture is not supported.%ESC%[0m
	goto :failed
)

cd /d "%SAFE_SCRIPT_DIR%"

:: Clear previous associative values
for /f "tokens=1* delims==" %%A in ('set arguments. 2^>nul') do set "%%A="

::::::::::::::::::::::::::::::: CORE FUNCTIONS

:parse_args
rem No setlocal here: arguments.* are set in the current scope so they reach :main
rem without an endlocal tunnel. A value only expands between quotes: the one of --text can hold
rem spaces, parentheses, ampersands, pipes or redirections
if "%~1"=="" goto :parse_args_done
set "arg=%~1"
shift
if not "%arg:~0,2%"=="--" goto :parse_args
set "key=%arg:~2%"
set "temp_val=%~1"
if not defined temp_val goto :parse_args_flag
if "%temp_val:~0,2%"=="--" goto :parse_args_flag
set "arguments.%key%=%temp_val%"
shift
goto :parse_args

:parse_args_flag
set "arguments.%key%=true"
goto :parse_args

:parse_args_done
if defined arguments.script_mode (
	set "script_mode_valid=0"
	if /i "%arguments.script_mode%"=="%BUILD_DOCKER%" set "script_mode_valid=1"
	if /i "%arguments.script_mode%"=="%FULL_DOCKER%" set "script_mode_valid=1"
	if /i "%arguments.script_mode%"=="%NATIVE%" set "script_mode_valid=1"
)

if defined arguments.script_mode if "%script_mode_valid%"=="1" (
	set "SCRIPT_MODE=%arguments.script_mode%"
)
if defined arguments.script_mode if "%script_mode_valid%"=="0" (
	echo Error: Invalid script mode argument: %arguments.script_mode%
	goto :failed
)
if defined arguments.docker_device (
	if /i "%arguments.docker_device%"=="true" (
		echo Error: --docker_device has no value
		goto :failed
	)
	set "DOCKER_DEVICE_STR=%arguments.docker_device%"
)
if defined arguments.docker_mode (
	if not "%arguments.docker_mode%"=="podman" (
		if not "%arguments.docker_mode%"=="compose" (
			if /i "%arguments.docker_mode%"=="true" (
				echo Error: --docker_mode has no value
			) else (
				echo Error: --docker_mode accepts only podman or compose as value
			)
			goto :failed
		)
	)
	set "DOCKER_MODE=%arguments.docker_mode%"
)
if defined arguments.script_mode (
	if /i "%arguments.script_mode%"=="true" (
		echo Error: --script_mode requires a value
		goto :failed
	)
	if /i not "%arguments.script_mode%"=="FULL_DOCKER" (
		setlocal enabledelayedexpansion
		for /f "tokens=1,2 delims==" %%A in ('set arguments. 2^>nul') do (
			set "argname=%%A"
			set "argname=!argname:arguments.=!"
			if not "!argname!"=="" (
				if /i not "!argname!"=="script_mode" (
					if /i not "!argname!"=="docker_device" (
						if /i not "!argname!"=="docker_mode" (
							echo Error: when --script_mode is not FULL_DOCKER, only --docker_device or --docker_mode are allowed. Invalid: --!argname!
							goto :failed
						)
					)
				)
			)
		)
		endlocal
	)
)
if not exist "%INSTALLED_LOG%" if /i not "%SCRIPT_MODE%"=="%BUILD_DOCKER%" (
	type nul > "%INSTALLED_LOG%"
)
if defined arguments.headless (
	if /i "%arguments.headless%"=="false" (
		setlocal enabledelayedexpansion
		for /f "tokens=1,2 delims==" %%A in ('set arguments. 2^>nul') do (
			set "argname=%%A"
			set "argname=!argname:arguments.=!"
			if not "!argname!"=="" (
				if /i not "!argname!"=="headless" (
					if /i not "!argname!"=="script_mode" (
						if /i not "!argname!"=="share" (
							echo Error: In non-headless mode only --share option is allowed. Invalid: --!argname!
							goto :failed
						)
					)
				)
			)
		)
		endlocal
	)
)
if defined arguments.share (
	if defined arguments.headless (
		if /i "%arguments.headless%"=="true" (
			echo Error: --share option is only allowed in non-headless mode
			goto :failed
		)
	)
)
if defined arguments.version (
	echo v%APP_VERSION%
	goto :eof
)
goto :main

::::::::::::::: DESKTOP APP
:make_shortcut
set "shortcut=%~1"
"%PS_EXE%" %PS_ARGS% -Command "$s=New-Object -ComObject WScript.Shell; $sc=$s.CreateShortcut('%shortcut%'); $sc.TargetPath='cmd.exe'; $sc.Arguments='/k ""cd /d """"%SAFE_SCRIPT_DIR%"""" && """"%APP_FILE%""""""'; $sc.WorkingDirectory='%SAFE_SCRIPT_DIR%'; $sc.IconLocation='%ICON_PATH%'; $sc.Save()"
exit /b

:build_gui
:: every launch but --headless, as check_desktop_app in ebook2audiobook.command
if /i not "%arguments.headless%"=="true" (
	if not exist "%STARTMENU_DIR%" mkdir "%STARTMENU_DIR%"
	if not exist "%STARTMENU_LNK%" (
		call :make_shortcut "%STARTMENU_LNK%"
		call :make_shortcut "%DESKTOP_LNK%"
	)
	for /f "skip=1 delims=" %%L in ('tasklist /v /fo csv /fi "imagename eq powershell.exe" 2^>nul') do (
		echo %%L | findstr /i "%APP_NAME%" >nul && (
			for /f "tokens=2 delims=," %%A in ("%%L") do (
				taskkill /PID %%~A /F >nul 2>&1
			)
		)
	)
	reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Uninstall\%APP_NAME%" /v "DisplayName" /d "%APP_NAME%" /f >nul 2>&1
	reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Uninstall\%APP_NAME%" /v "DisplayVersion" /d "%APP_VERSION%" /f >nul 2>&1
	reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Uninstall\%APP_NAME%" /v "Publisher" /d "ebook2audiobook Team" /f >nul 2>&1
	reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Uninstall\%APP_NAME%" /v "InstallLocation" /d "%SAFE_SCRIPT_DIR%" /f >nul 2>&1
	reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Uninstall\%APP_NAME%" /v "UninstallString" /d "\"%UNINSTALLER%\"" /f >nul 2>&1
	reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Uninstall\%APP_NAME%" /v "DisplayIcon" /d "%ICON_PATH%" /f >nul 2>&1
	reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Uninstall\%APP_NAME%" /v "NoModify" /t REG_DWORD /d 1 /f >nul 2>&1
	reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Uninstall\%APP_NAME%" /v "NoRepair" /t REG_DWORD /d 1 /f >nul 2>&1
	start "%APP_NAME%" /min "%PS_EXE%" %PS_ARGS% -File "%BROWSER_HELPER%" -HostName "%TEST_HOST%" -Port %TEST_PORT%
)
exit /b 0
:::::: END OF DESKTOP APP

:get_iso3_lang
set "ISO3_LANG=eng"
if /i "%~1"=="en" set "ISO3_LANG=eng"
if /i "%~1"=="fr" set "ISO3_LANG=fra"
if /i "%~1"=="de" set "ISO3_LANG=deu"
if /i "%~1"=="it" set "ISO3_LANG=ita"
if /i "%~1"=="es" set "ISO3_LANG=spa"
if /i "%~1"=="pt" set "ISO3_LANG=por"
if /i "%~1"=="ar" set "ISO3_LANG=ara"
if /i "%~1"=="tr" set "ISO3_LANG=tur"
if /i "%~1"=="ru" set "ISO3_LANG=rus"
if /i "%~1"=="bn" set "ISO3_LANG=ben"
if /i "%~1"=="zh" set "ISO3_LANG=chi_sim"
if /i "%~1"=="fa" set "ISO3_LANG=fas"
if /i "%~1"=="hi" set "ISO3_LANG=hin"
if /i "%~1"=="hu" set "ISO3_LANG=hun"
if /i "%~1"=="id" set "ISO3_LANG=ind"
if /i "%~1"=="jv" set "ISO3_LANG=jav"
if /i "%~1"=="ja" set "ISO3_LANG=jpn"
if /i "%~1"=="ko" set "ISO3_LANG=kor"
if /i "%~1"=="pl" set "ISO3_LANG=pol"
if /i "%~1"=="sv" set "ISO3_LANG=swe"
if /i "%~1"=="ta" set "ISO3_LANG=tam"
if /i "%~1"=="te" set "ISO3_LANG=tel"
if /i "%~1"=="yo" set "ISO3_LANG=yor"
exit /b

:check_path_length
:: piper-tts bundles espeak-ng 1.52, which opens its data folder from a path of 229 bytes at most on Windows: past it
:: piper stops with "Error processing file '...phontab'". That folder sits 50 bytes below SAFE_SCRIPT_DIR, so
:: SAFE_SCRIPT_DIR is 179 bytes at most (a non-ASCII character takes 2 to 4). Checked at every start, before anything is
:: installed: an installed folder stops too, piper would fail there in the middle of a conversion. Moved, it keeps its
:: python_env (check_uv adopts it) and its models. No parenthesized block around the path, which can hold ( ) or &, and
:: no check at all if PowerShell cannot count it
set "ESPEAK_DATA_SUFFIX=\%PYTHON_ENV%\Lib\site-packages\piper\espeak-ng-data"
set "ROOT_BYTES="
set "MAX_ROOT_BYTES="
for /f "tokens=1,2" %%a in ('%PS_EXE% %PS_ARGS% -Command "$r=[Text.Encoding]::UTF8.GetByteCount($env:SAFE_SCRIPT_DIR); $m=229-$env:ESPEAK_DATA_SUFFIX.Length; [string]$r+' '+$m"') do (
	set "ROOT_BYTES=%%a"
	set "MAX_ROOT_BYTES=%%b"
)
if not defined MAX_ROOT_BYTES exit /b 0
if %ROOT_BYTES% LEQ %MAX_ROOT_BYTES% exit /b 0
echo %ESC%[31m=============== Error: the path of this ebook2audiobook folder is too long: %ROOT_BYTES% bytes, %MAX_ROOT_BYTES% at most (a non-ASCII character takes 2 to 4).%ESC%[0m
echo   "%SAFE_SCRIPT_DIR%"
echo The piper engine cannot read its espeak-ng data from a longer path:
echo move this folder to a shorter path, then with a pip or pipx install set E2A_HOME to its new path.
exit /b 1

:check_python
:: full_docker: the image python is used as is, nothing to install
if "%SCRIPT_MODE%"=="%FULL_DOCKER%" exit /b 0
set "CURRENT_ENV="
if defined VIRTUAL_ENV ( set "CURRENT_ENV=%VIRTUAL_ENV%" )
if defined CONDA_PREFIX ( set "CURRENT_ENV=%CONDA_PREFIX%" )
if defined CURRENT_ENV (
	if /i not "%CURRENT_ENV%"=="%SAFE_SCRIPT_DIR%\%PYTHON_ENV%" (
		echo Current python virtual environment detected: "%CURRENT_ENV%".
		echo This script runs with its own virtual env and must be out of any other virtual environment.
		goto :failed
	)
)
where.exe /Q uv
if errorlevel 1 (
	echo Uv is not installed.
	echo Installing Uv...
	"%PS_EXE%" %PS_ARGS% -Command "iwr -useb %UV_INSTALLER_PS1% | iex"
	where.exe /Q uv
	if errorlevel 1 (
		echo %ESC%[31m=============== uv failed.%ESC%[0m
		goto :failed
	)
	echo %ESC%[32m=============== uv OK ===============%ESC%[0m
	findstr /i /x "uv" "%INSTALLED_LOG%" >nul 2>&1
	if errorlevel 1 (
		echo uv>>"%INSTALLED_LOG%"
	)
	goto :restart_script
)
:: native + build_docker: python comes from uv (installed in uv's own dir), the OS python is never used
rem python per device, as DeviceInstaller.check_pyvenv: Windows has no jetson, so always MAX_PYTHON_VERSION
set "PYTHON_VERSION=%MAX_PYTHON_VERSION%"
uv python find --system --python-preference only-managed %PYTHON_VERSION% >nul 2>&1
if errorlevel 1 (
	echo Installing python %PYTHON_VERSION% via uv...
	uv python install %PYTHON_VERSION%
	if errorlevel 1 goto :failed
)
set "PY_CMD="
for /f "delims=" %%P in ('uv python find --system --python-preference only-managed %PYTHON_VERSION% 2^>nul') do if not defined PY_CMD set "PY_CMD=%%P"
if not defined PY_CMD (
	echo %ESC%[31m=============== python %PYTHON_VERSION% from uv cannot be resolved.%ESC%[0m
	goto :failed
)
exit /b 0

:check_scoop
where.exe /Q scoop >nul 2>&1
if errorlevel 1 (
	echo Scoop is not installed.
	if defined SCOOP (
		if exist "%SCOOP%" rmdir /s /q "%SCOOP%"
	) else if exist "%USERPROFILE%\scoop" (
		rmdir /s /q "%USERPROFILE%\scoop"
	)
	echo Installing Scoop…
	"%PS_EXE%" %PS_ARGS% -Command "irm get.scoop.sh -OutFile '%TEMP%\install_scoop.ps1'"
	"%PS_EXE%" %PS_ARGS% -File "%TEMP%\install_scoop.ps1" -RunAsAdmin || (
		del "%TEMP%\install_scoop.ps1" >nul 2>&1
		net session >nul 2>&1
		if not errorlevel 1 (
			goto :restart_script
		)
		exit /b 1
	)
	del "%TEMP%\install_scoop.ps1" >nul 2>&1
	findstr /i /x "scoop" "%INSTALLED_LOG%" >nul 2>&1
	if errorlevel 1 echo scoop>>"%INSTALLED_LOG%"
	"%PS_EXE%" %PS_ARGS% -Command "scoop bucket add muggle https://github.com/hu3rror/scoop-muggle.git"
	"%PS_EXE%" %PS_ARGS% -Command "scoop bucket add extras"
	"%PS_EXE%" %PS_ARGS% -Command "scoop bucket add versions"
	echo %ESC%[33m=============== scoop OK ===============%ESC%[0m
	type nul > "%SAFE_SCRIPT_DIR%\.after-scoop"
	goto :restart_script
)
call :check_scoop_buckets
exit /b 0

:check_scoop_buckets
"%PS_EXE%" %PS_ARGS% -Command "scoop bucket list" > "%TEMP%\scoop_buckets.txt" 2>&1
set "_MISSING_BUCKETS="
findstr /i "muggle" "%TEMP%\scoop_buckets.txt" >nul 2>&1 || set "_MISSING_BUCKETS=!_MISSING_BUCKETS! muggle"
findstr /i "extras" "%TEMP%\scoop_buckets.txt" >nul 2>&1 || set "_MISSING_BUCKETS=!_MISSING_BUCKETS! extras"
findstr /i "versions" "%TEMP%\scoop_buckets.txt" >nul 2>&1 || set "_MISSING_BUCKETS=!_MISSING_BUCKETS! versions"
del "%TEMP%\scoop_buckets.txt" >nul 2>&1
if defined _MISSING_BUCKETS (
	echo Scoop Buckets are not installed.
	echo Installing Scoop Buckets…
	"%PS_EXE%" %PS_ARGS% -Command "$WarningPreference='SilentlyContinue'; scoop install git; scoop bucket add muggle %SCOOP_BUCKETS_URL%; scoop bucket add extras; scoop bucket add versions"
	call "%SCOOP_SHIMS%\git.exe" config --global credential.helper
	del "%SAFE_SCRIPT_DIR%\.after-scoop" >nul 2>&1
	echo %ESC%[32m=============== Scoop Buckets OK ===============%ESC%[0m
)
exit /b 0

:check_programs
setlocal EnableDelayedExpansion
for %%p in (%HOST_PROGRAMS%) do (
	set "prog=%%p"
	set "_found=0"
	if "%%p"=="nodejs"  set "prog=node"
	if "%%p"=="calibre" set "prog=ebook-convert"
	if "%%p"=="!FFMPEG_PKG!" set "prog=ffmpeg"
	if "%%p"=="rustup" (
		if exist "%SAFE_USERPROFILE%\scoop\apps\rustup\current\.cargo\bin\rustup.exe" set "_found=1"
	)
	if "!_found!"=="0" (
		where.exe /Q !prog! >nul 2>&1
		if errorlevel 1 (
			set "missing_prog_array=!missing_prog_array! %%p"
		) else (
			if "%%p"=="!FFMPEG_PKG!" (
				call :check_ffmpeg_variant
			)
		)
	)
)
endlocal & set "missing_prog_array=%missing_prog_array%"
if not "%missing_prog_array%"=="" (
	echo Installing missing programs…
	setlocal EnableDelayedExpansion
	for %%p in (%missing_prog_array%) do (
		set "prog=%%p"
		"%PS_EXE%" %PS_ARGS% -Command "scoop install %%p"
		if "%%p"=="tesseract" (
			where.exe /Q !prog!
			if not errorlevel 1 (
				call :get_iso3_lang "%OS_LANG%"
				echo Detected system language: %OS_LANG% → downloading OCR language: !ISO3_LANG!
				set "tessdata=%SCOOP_APPS%\tesseract\current\tessdata"
				if not exist "!tessdata!" mkdir "!tessdata!"
				if not exist "!tessdata!\!ISO3_LANG!.traineddata" (
					call :download_tessdata "!ISO3_LANG!" "!tessdata!" || exit /b 1
				)
				if exist "!tessdata!\!ISO3_LANG!.traineddata" (
					echo Tesseract OCR language !ISO3_LANG! installed in !tessdata!
				) else (
					echo Failed to install OCR language !ISO3_LANG!
				)
			)
		)
		if "%%p"=="python" (
			set "PY_FOUND="
			where.exe /Q python  && set PY_FOUND=1
			where.exe /Q python3 && set PY_FOUND=1
			where.exe /Q py	  && set PY_FOUND=1
			if not defined PY_FOUND (
				echo %ESC%[31m=============== %%p failed.%ESC%[0m
				exit /b 1
			)
		)
		if "%%p"=="nodejs" (
			set "prog=node"
		)
		if "%%p"=="!FFMPEG_PKG!" (
			set "prog=ffmpeg"
			call :resolve_ffmpeg_variant
			if exist "!FFMPEG_BIN!\ffmpeg.exe" (
				echo !PATH! | findstr /i /c:"!FFMPEG_BIN!" >nul 2>&1 || (
					set "PATH=!FFMPEG_BIN!;!PATH!"
				)
			)
		)
		if "%%p"=="rustup" (
			if exist "%SAFE_USERPROFILE%\scoop\apps\rustup\current\.cargo\bin\rustup.exe" (
				set "_RUSTUP_PATH=%SAFE_USERPROFILE%\scoop\apps\rustup\current\.cargo\bin"
				echo !PATH! | findstr /i /c:"!_RUSTUP_PATH!" >nul 2>&1 || (
					set "PATH=!_RUSTUP_PATH!;!PATH!"
				)
			)
		)
		where.exe /Q !prog!
		if not errorlevel 1 (
			echo %ESC%[32m=============== %%p OK! ===============%ESC%[0m
			findstr /i /x "%%p" "%INSTALLED_LOG%" >nul 2>&1
			if errorlevel 1 (
				echo %%p>>"%INSTALLED_LOG%"
			)
		) else (
			echo %ESC%[31m=============== %%p failed.%ESC%[0m
			exit /b 1
		)
	)
	endlocal & set "PATH=%PATH%"
	"%PS_EXE%" %PS_ARGS% -Command "$cp=[System.Environment]::GetEnvironmentVariable('Path','User'); $np=$cp; @('%SCOOP_SHIMS%','%SCOOP_APPS%','%UV_INSTALL_DIR%','%NODE_PATH%') | Where-Object {$_ -and $cp -notlike ('*'+$_+'*')} | ForEach-Object {$np+=(';'+$_)}; [System.Environment]::SetEnvironmentVariable('Path',$np,'User')"
	set "missing_prog_array="
)
:: scoop rustup sets CARGO_HOME/RUSTUP_HOME/PATH at user scope only, export them here so the device/python packages built next in this process reach cargo
set "_RUSTUP_DIR=%SAFE_USERPROFILE%\scoop\apps\rustup\current"
if exist "%_RUSTUP_DIR%\.cargo\bin\rustup.exe" if not defined CARGO_HOME set "CARGO_HOME=%_RUSTUP_DIR%\.cargo"
if exist "%_RUSTUP_DIR%\.cargo\bin\rustup.exe" if not defined RUSTUP_HOME set "RUSTUP_HOME=%_RUSTUP_DIR%\.rustup"
if exist "%_RUSTUP_DIR%\.cargo\bin\rustup.exe" where.exe /Q cargo >nul 2>&1 || set "PATH=%_RUSTUP_DIR%\.cargo\bin;%PATH%"
set "_RUSTUP_DIR="
exit /b 0

:resolve_ffmpeg_variant
:: picks the scoop ffmpeg package matching the host architecture:
:: amd64 -> ffmpeg-shared (main bucket) / arm64 -> ffmpeg-shared-nightly (versions bucket, native winarm64)
if /i "%ARCH%"=="ARM64" (
	set "FFMPEG_PKG=ffmpeg-shared-nightly"
) else (
	set "FFMPEG_PKG=ffmpeg-shared"
)
set "FFMPEG_BIN=%SCOOP_HOME%\apps\%FFMPEG_PKG%\current\bin"
exit /b 0

:check_ffmpeg_variant
setlocal EnableDelayedExpansion
call :resolve_ffmpeg_variant
:: not ffmpeg_pkg: variable names ignore case, it would overwrite FFMPEG_PKG
set "ffmpeg_build=none"
set "tmp_file=%INSTALLED_LOG%.tmp"
if exist "%SCOOP_HOME%\apps\!FFMPEG_PKG!\current\bin\avcodec-*.dll" (
	set "ffmpeg_build=shared"
) else if exist "%SCOOP_HOME%\apps\!FFMPEG_PKG!\current\bin\ffmpeg.exe" (
	set "ffmpeg_build=static"
) else if exist "%SCOOP_HOME%\apps\ffmpeg\current\bin\ffmpeg.exe" (
	set "ffmpeg_build=static"
) else if exist "%SCOOP_HOME%\apps\ffmpeg-nightly\current\bin\ffmpeg.exe" (
	set "ffmpeg_build=static"
) else (
	call :check_other_ffmpeg
)
if "%ffmpeg_build%"=="static" (
	echo Static ffmpeg detected, swapping to !FFMPEG_PKG!...
	for %%a in (ffmpeg ffmpeg-shared ffmpeg-nightly ffmpeg-shared-nightly) do (
		if exist "%SCOOP_HOME%\apps\%%a\current" call scoop uninstall %%a >nul 2>&1
	)
	call scoop install !FFMPEG_PKG! || (echo [xx] install failed & exit /b 1)
	if exist "%INSTALLED_LOG%" (
		findstr /v /i /r /c:"^ffmpeg" "%INSTALLED_LOG%" > "%tmp_file%" 2>nul
	) else (
		type nul > "%tmp_file%"
	)
	>>"%tmp_file%" echo !FFMPEG_PKG!
	move /y "%tmp_file%" "%INSTALLED_LOG%" >nul
	echo swap complete, .installed updated.
)
endlocal
exit /b 0

:check_other_ffmpeg
:: ffmpeg from elsewhere, winget or a manual install: fine with its DLLs in one of the folders register_dlls() of app.py
:: looks in. A static one stays there, the shared build of scoop comes next to it
set "ffmpeg_build=static"
set "ffmpeg_dir="
for /f "delims=" %%I in ('where.exe ffmpeg 2^>nul') do if not defined ffmpeg_dir set "ffmpeg_dir=%%~dpI"
if exist "%ffmpeg_dir%avcodec-*.dll" set "ffmpeg_build=shared"
if exist "%ProgramFiles%\ffmpeg\bin\avcodec-*.dll" set "ffmpeg_build=shared"
if exist "%LOCALAPPDATA%\Microsoft\WinGet\Links\avcodec-*.dll" set "ffmpeg_build=shared"
exit /b 0

:install_wsl
if "%SCRIPT_MODE%"=="%BUILD_DOCKER%" (
	echo WSL2 is required to build Linux containers.
	echo.
	echo ==================================================
	echo WSL and %DOCKER_WSL_CONTAINER% will now be installed.
	echo ==================================================
	pause
	wsl --unregister %DOCKER_WSL_CONTAINER% >nul 2>&1
	wsl --update
	wsl --install -d %DOCKER_WSL_CONTAINER% --no-launch
	echo.
	echo %DOCKER_WSL_CONTAINER% setup complete. Configuring for Docker…
	wsl --shutdown
	timeout /t 3 /nobreak >nul
	wsl --user root -- echo "%DOCKER_WSL_CONTAINER% OK" >nul 2>&1
	if errorlevel 1 (
		echo %ESC%[31m=============== %DOCKER_WSL_CONTAINER% installation failed.%ESC%[0m
		goto :failed
	)
	for /f %%A in ('powershell -NoProfile -Command "Get-ChildItem 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Lxss' | Where-Object { (Get-ItemProperty $_.PSPath).DistributionName -eq '%DOCKER_WSL_CONTAINER%' } | Select-Object -ExpandProperty PSChildName"') do (
		reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Lxss\%%A" /v DefaultUid /t REG_DWORD /d 0 /f >nul
	)
	echo [wsl2] > "%USERPROFILE%\.wslconfig"
	echo memory=4GB >> "%USERPROFILE%\.wslconfig"
	wsl --shutdown
	echo %ESC%[33m=============== WSL2 OK ===============%ESC%[0m
)
goto :restart_script

:install_docker
if "%SCRIPT_MODE%"=="%BUILD_DOCKER%" (
	echo Installing Docker inside WSL2…
	wsl --user root -d %DOCKER_WSL_CONTAINER% -- bash -c "echo 'WSL is ready'" >nul 2>&1
	if errorlevel 1 (
		echo %ESC%[31m=============== WSL %DOCKER_WSL_CONTAINER% is not ready. Initializing…%ESC%[0m
		wsl --user root -d %DOCKER_WSL_CONTAINER% -- bash -c "apt-get update" >nul 2>&1
		wsl --shutdown
		timeout /t 3 /nobreak >nul
	)
	echo Downloading and installing Docker…
	wsl --user root -d %DOCKER_WSL_CONTAINER% -- bash -c "apt-get update && apt-get install -y curl"
	wsl --user root -d %DOCKER_WSL_CONTAINER% -- bash -c "curl -fsSL https://get.docker.com | SKIP_SLEEP=1 sh"
	if errorlevel 1 (
		echo %ESC%[31m=============== docker install failed.%ESC%[0m
		echo Try running: wsl --user root -d %DOCKER_WSL_CONTAINER%
		echo Then manually run: curl -fsSL https://get.docker.com ^| sh
		goto :failed
	)
	echo Enabling systemd…
	wsl --user root -d %DOCKER_WSL_CONTAINER% -- bash -c "echo '[boot]' > /etc/wsl.conf && echo 'systemd=true' >> /etc/wsl.conf"
	wsl --shutdown
	echo %ESC%[33m=============== docker OK ===============%ESC%[0m
)
goto :restart_script

:download_tessdata
setlocal
set "_LANG=%~1"
set "_DEST=%~2"
"%PS_EXE%" %PS_ARGS% -Command "Invoke-WebRequest -Uri '%TESSDATA_BASE_URL%/%_LANG%.traineddata' -OutFile '%_DEST%\%_LANG%.traineddata' -ErrorAction Stop"
set "RC=%errorlevel%"
endlocal & exit /b %RC%

:check_uv
if "%SCRIPT_MODE%"=="%NATIVE%" (
	rem python + uv ready, OS programs next, then venv + device/python packages
	call :check_scoop
	if errorlevel 1 goto :failed
	call :check_programs
	if errorlevel 1 goto :failed
)
if "%SCRIPT_MODE%"=="%NATIVE%" (
	if exist "%SAFE_SCRIPT_DIR%\%PYTHON_ENV%\" (
		if not exist "%SAFE_SCRIPT_DIR%\%PYTHON_ENV%\pyvenv.cfg" (
			echo %PYTHON_ENV% is not a virtualenv - removing...
			rmdir /s /q "%SAFE_SCRIPT_DIR%\%PYTHON_ENV%"
			if exist "%SAFE_SCRIPT_DIR%\%PYTHON_ENV%\" goto :failed
		) else (
			rem another python than PYTHON_VERSION, e.g. 3.11 from an older install: --allow-existing would swap the interpreter
			rem but keep the packages in the old Lib and the .provisioned marker, leaving an empty venv never reprovisioned
			rem DisableDelayedExpansion is in force here so !VAR! stays literal: compare on the for variables, test with if defined
			set "VENV_PYVER="
			for /f "tokens=2 delims==" %%v in ('findstr /b /c:"version_info" /c:"version " "%SAFE_SCRIPT_DIR%\%PYTHON_ENV%\pyvenv.cfg"') do for /f "tokens=1,2 delims=. " %%a in ("%%v") do if "%%a.%%b"=="%PYTHON_VERSION%" set "VENV_PYVER=%%a.%%b"
			if not defined VENV_PYVER (
				echo %PYTHON_ENV% is not python %PYTHON_VERSION% - removing and recreating...
				rmdir /s /q "%SAFE_SCRIPT_DIR%\%PYTHON_ENV%"
				if exist "%SAFE_SCRIPT_DIR%\%PYTHON_ENV%\" goto :failed
			)
		)
	)
	if exist "%SAFE_SCRIPT_DIR%\%PYTHON_ENV%\" (
		if exist "%SAFE_SCRIPT_DIR%\%PYTHON_ENV%\pyvenv.cfg" (
			uv venv "%SAFE_SCRIPT_DIR%\%PYTHON_ENV%" --python "%PY_CMD%" --allow-existing >nul 2>&1
			if errorlevel 1 (
				echo %PYTHON_ENV% is inconsistent - removing and recreating...
				rmdir /s /q "%SAFE_SCRIPT_DIR%\%PYTHON_ENV%"
				if exist "%SAFE_SCRIPT_DIR%\%PYTHON_ENV%\" goto :failed
			)
		)
	)
	if not exist "%SAFE_SCRIPT_DIR%\%PYTHON_ENV%\" (
		echo Creating ./%PYTHON_ENV% with python %PYTHON_VERSION% via uv...
		uv venv "%SAFE_SCRIPT_DIR%\%PYTHON_ENV%" --python "%PY_CMD%"
		if errorlevel 1 goto :failed
	)
	set "VIRTUAL_ENV=%SAFE_SCRIPT_DIR%\%PYTHON_ENV%"
	set "PATH=%SAFE_SCRIPT_DIR%\%PYTHON_ENV%\Scripts;%PATH%"
	set "PY_CMD=%SAFE_SCRIPT_DIR%\%PYTHON_ENV%\Scripts\python.exe"
	if not exist "%SAFE_SCRIPT_DIR%\%PYTHON_ENV%\.provisioned" (
		set "DEVICE_INFO_STR="
		call :check_device_info "%SCRIPT_MODE%"
		if errorlevel 1 goto :failed
		if not defined DEVICE_INFO_STR (
			echo check_device_info^(^) error: result is empty
			goto :failed
		)
		call :install_device_packages
		if errorlevel 1 goto :failed
		call :install_python_packages
		if errorlevel 1 goto :failed
		> "%SAFE_SCRIPT_DIR%\%PYTHON_ENV%\.provisioned" echo %APP_VERSION%
	)
)
exit /b 0

:check_wsl
where.exe /Q wsl
if errorlevel 1 (
	echo WSL is not installed.
	exit /b 1
)
for /f "tokens=3" %%A in (
	'reg query "HKCU\Software\Microsoft\Windows\CurrentVersion\Lxss" /v DefaultVersion 2^>nul ^| find "DefaultVersion"'
) do set "WSL_VERSION=%%A"
if not "%WSL_VERSION%"=="0x2" (
	echo WSL2 is not configured as default.
	exit /b 1
)
wsl -l -q 2>nul | findstr /R /C:".*" >nul
if errorlevel 1 (
	echo No WSL Linux distribution installed.
	exit /b 1
)
for /f "delims=" %%a in ('wsl echo $WSL_DISTRO_NAME') do set "DOCKER_WSL_CONTAINER=%%a"
exit /b 0

:check_docker
if "%DOCKER_MODE%"=="podman" (
	where.exe /Q podman-compose.exe
	if not errorlevel 1 (
		podman-compose version >nul 2>&1
		if not errorlevel 1 (
			echo Podman Desktop detected.
			set "PODMAN_DESKTOP=1"
			exit /b 0
		)
	)
	echo Podman is not installed.
	exit /b 1
)
where.exe /Q docker.exe
if not errorlevel 1 (
	docker version >nul 2>&1
	if not errorlevel 1 (
		echo Docker Desktop detected.
		set "DOCKER_DESKTOP=1"
		exit /b 0
	)
)
wsl --user root -d %DOCKER_WSL_CONTAINER% -- which docker >nul 2>&1
if errorlevel 1 (
	echo Docker is not installed inside WSL2.
	exit /b 1
)
exit /b 0

:check_docker_daemon
if "%PODMAN_DESKTOP%"=="1" exit /b 0
if "%DOCKER_DESKTOP%"=="1" (
	docker info >nul 2>&1
	if not errorlevel 1 exit /b 0
	echo Docker Desktop daemon is not running. Please start Docker Desktop.
	exit /b 1
)
wsl --user root -d %DOCKER_WSL_CONTAINER% -- docker info >nul 2>&1
if not errorlevel 1 exit /b 0
echo Starting Docker daemon inside WSL2…
wsl --user root -d %DOCKER_WSL_CONTAINER% -- service docker start >nul 2>&1
if errorlevel 1 (
	echo Docker failed to start
	exit /b 1
)

:wait_docker
timeout /t 3 /nobreak >nul
set /a DOCKER_RETRIES+=1
if %DOCKER_RETRIES% geq 20 (
	echo Docker daemon failed to start after 60 seconds.
	exit /b 1
)
wsl --user root -d %DOCKER_WSL_CONTAINER% -- docker info >nul 2>&1
if errorlevel 1 goto :wait_docker
echo Docker daemon is ready.
exit /b 0

:check_device_info
set "ARG=%~1"
set "DEVICE_INFO_STR="
for /f "delims=" %%I in ('call "%PY_CMD%" -c "script_mode='%SCRIPT_MODE%'; import sys; from lib.classes.device_installer import DeviceInstaller as D; print(D().check_device_info(sys.argv[1]))" "%ARG%"') do set "DEVICE_INFO_STR=%%I"
if not defined DEVICE_INFO_STR (
	echo DEVICE_INFO_STR is empty
	exit /b 1
)
exit /b 0

:json_get
setlocal enabledelayedexpansion
set "KEY=%~1"
set "JSON_VALUE="
for /f "delims=" %%i in ('%PS_EXE% %PS_ARGS% -Command "$env:DEVICE_INFO_STR | ConvertFrom-Json | Select-Object -ExpandProperty %KEY%"') do set "JSON_VALUE=%%i"
if "!JSON_VALUE!"=="" (
	echo No key nor value found for %KEY%
	endlocal & exit /b 1
)
endlocal & set "DEVICE_TAG=%JSON_VALUE%"
exit /b 0

:install_device_packages
"%PY_CMD%" -c "import sys, os; from lib.classes.device_installer import DeviceInstaller; device = DeviceInstaller(); sys.exit(device.install_device_packages(os.environ.get('DEVICE_INFO_STR', '')))"
exit /b %errorlevel%

:install_python_packages
echo Installing python dependencies…
"%PY_CMD%" -c "import sys; from lib.classes.device_installer import DeviceInstaller; device = DeviceInstaller(); sys.exit(device.install_python_packages())"
exit /b %errorlevel%

:check_sitecustomized
set "src_pyfile=%SAFE_SCRIPT_DIR%\components\sitecustomize.py"
set "site_packages_path="
for /f "delims=" %%a in ('call "%PY_CMD%" -c "import sysconfig;print(sysconfig.get_paths()[\"purelib\"])"') do (
	set "site_packages_path=%%a"
)
if "%site_packages_path%"=="" (
	echo [WARN] Could not detect Python site-packages
	exit /b 1
)
set "dst_pyfile=%site_packages_path%\sitecustomize.py"
if not exist "%dst_pyfile%" (
	copy /y "%src_pyfile%" "%dst_pyfile%" >nul
	if errorlevel 1 (
		echo %ESC%[31m=============== sitecustomize.py hook error: copy failed.%ESC%[0m
		exit /b 1
	)
	exit /b 0
)
:: xcopy /d only overwrites when source is newer than destination
:: destination ends with '\' so xcopy treats it as a directory, no F/D prompt, no wildcard target
xcopy /d /y "%src_pyfile%" "%site_packages_path%\" >nul
if errorlevel 1 (
	echo %ESC%[31m=============== sitecustomize.py hook update failed.%ESC%[0m
	exit /b 1
)
exit /b 0

:build_docker_image
setlocal enabledelayedexpansion
set "ARG_ESCAPED="
if defined ARG set "ARG_ESCAPED=%DEVICE_INFO_STR:"=\"%"
if "%DOCKER_MODE%"=="podman" (
	if "%PODMAN_DESKTOP%"=="0" (
		echo podman-compose is not running.
		endlocal 
		exit /b 1
	)
) else if "%DOCKER_MODE%"=="compose" (
	if "%DOCKER_DESKTOP%"=="0" (
		echo docker compose is not running.
		endlocal 
		exit /b 1
	)
)
set "DOCKER_IMG_NAME=%DOCKER_IMG_NAME%:%DEVICE_TAG%"
set "cmd_options="
set "py_vers=%PYTHON_VERSION%"
set "ARG_NQ=%DEVICE_INFO_STR:"=%"
for /f "tokens=2 delims=[]" %%a in ("!ARG_NQ!") do for /f "tokens=1,2 delims=, " %%b in ("%%a") do set "py_vers=%%b.%%c"
if /i "%DEVICE_TAG:~0,2%"=="cu" (
    set "cmd_options=--gpus all"
) else if /i "%DEVICE_TAG:~0,6%"=="jetson" (
    set "cmd_options=--runtime nvidia --gpus all"
) else if /i "%DEVICE_TAG:~0,4%"=="rocm" (
    set "cmd_options=--device=/dev/kfd --device=/dev/dri"
) else if /i "%DEVICE_TAG%"=="xpu" (
    set "cmd_options=--device=/dev/dri"
) else if /i "%DEVICE_TAG%"=="vulkan" (
    set "cmd_options=--device=/dev/dri"
) else if /i "%DEVICE_TAG%"=="mps" (
    set "cmd_options="
) else if /i "%DEVICE_TAG%"=="cpu" (
    set "cmd_options="
)
set "hsa_override="
if /i "%DEVICE_TAG:~0,4%"=="rocm" for /f "delims=" %%v in ('call "%PY_CMD%" -c "import sys; sys.path.insert(0, sys.argv[1]); import detect_gpu; print(detect_gpu.handle_rocm_override() or '')" "%SAFE_SCRIPT_DIR%\components" 2^>nul') do set "hsa_override=%%v"
if defined hsa_override set "cmd_options=%cmd_options% -e HSA_OVERRIDE_GFX_VERSION=%hsa_override%"
if /i "%DEVICE_TAG%"=="cpu" (
    set "COMPOSE_PROFILES=cpu"
) else if /i "%DEVICE_TAG%"=="mps" (
    set "COMPOSE_PROFILES=cpu"
) else if /i "%DEVICE_TAG:~0,2%"=="cu" (
    set "COMPOSE_PROFILES=cuda"
) else if /i "%DEVICE_TAG:~0,6%"=="jetson" (
    set "COMPOSE_PROFILES=jetson"
) else if /i "%DEVICE_TAG:~0,4%"=="rocm" (
    set "COMPOSE_PROFILES=rocm"
) else if /i "%DEVICE_TAG%"=="xpu" (
    set "COMPOSE_PROFILES=xpu"
) else if /i "%DEVICE_TAG%"=="vulkan" (
    set "COMPOSE_PROFILES=vulkan"
) else (
    set "COMPOSE_PROFILES=cpu"
)
set "SERVICE=ebook2audiobook-%COMPOSE_PROFILES%"
if "%DOCKER_DESKTOP%"=="1" (
	set "wsl_cmd="
    set "WSL_DIR=%SAFE_SCRIPT_DIR%"
) else (
	set "wsl_cmd=wsl --user root -d %DOCKER_WSL_CONTAINER% --"
    for /f "delims=" %%i in ('wsl --user root -d %DOCKER_WSL_CONTAINER% -- wslpath "%SAFE_SCRIPT_DIR:\=/%"') do set "WSL_DIR=%%i"
)
rem a vulkan image runs on the CPU too: without /dev/dri (no GPU, Docker Desktop, Podman) it is run like the cpu image
if /i "%DEVICE_TAG%"=="vulkan" (
	set "HAS_DRI=0"
	if defined wsl_cmd if not "%DOCKER_MODE%"=="podman" %wsl_cmd% test -e /dev/dri >nul 2>&1 && set "HAS_DRI=1"
	if "!HAS_DRI!"=="0" (
		set "cmd_options="
		set "COMPOSE_PROFILES=cpu"
		set "SERVICE=ebook2audiobook-cpu"
	)
)
call :get_iso3_lang "%OS_LANG%"
set "ISO3_LANG=!ISO3_LANG!"
if "%DOCKER_MODE%"=="podman" (
    echo Using podman build
    cd /d "%SAFE_SCRIPT_DIR%"
    podman build --format docker --no-cache --network=host --build-arg PYTHON_VERSION="%py_vers%" --build-arg APP_VERSION="%APP_VERSION%" --build-arg DEVICE_TAG="%DEVICE_TAG%" --build-arg DOCKER_DEVICE_STR="%ARG_ESCAPED%" --build-arg DOCKER_PROGRAMS_STR="%DOCKER_PROGRAMS%" --build-arg CALIBRE_INSTALLER_URL="%DOCKER_CALIBRE_INSTALLER_URL%" --build-arg ISO3_LANG="%ISO3_LANG%" -t "%DOCKER_IMG_NAME%" -f Dockerfile .
	if errorlevel 1 (
		echo Build failed
		endlocal 
		exit /b 1
	)
	set "podman_prefix=set "DEVICE_TAG=%DEVICE_TAG%" &&"
	if defined hsa_override set "podman_prefix=set "HSA_OVERRIDE_GFX_VERSION=%hsa_override%" ^&^& set "DEVICE_TAG=%DEVICE_TAG%" ^&^&"
	echo Docker image ready. To run your docker:
	echo Podman Compose:
	echo 	GUI mode:
	echo 		!podman_prefix! podman-compose -f podman-compose.yml --profile %COMPOSE_PROFILES% up
	echo 	Headless mode:
	echo   		!podman_prefix! podman-compose -f podman-compose.yml --profile %COMPOSE_PROFILES% run --rm -v "/mnt/c/Users/myname/whatever/custom_voice:/app/custom_voice" %SERVICE% --headless --ebook "/app/ebooks/tests/test_eng.txt" --tts_engine yourtts --language eng --voice "/app/Desktop/myvoice.wav" etc.
) else if "%DOCKER_MODE%"=="compose" (
    if "%DOCKER_DESKTOP%"=="1" (
		echo Using docker compose
        docker compose --profile "%COMPOSE_PROFILES%" build --no-cache --build-arg PYTHON_VERSION="%py_vers%" --build-arg APP_VERSION="%APP_VERSION%" --build-arg DEVICE_TAG="%DEVICE_TAG%" --build-arg DOCKER_DEVICE_STR="%ARG_ESCAPED%" --build-arg DOCKER_PROGRAMS_STR="%DOCKER_PROGRAMS%" --build-arg CALIBRE_INSTALLER_URL="%DOCKER_CALIBRE_INSTALLER_URL%" --build-arg ISO3_LANG="%ISO3_LANG%"
    ) else (
		echo Using docker compose into WSL2 %DOCKER_WSL_CONTAINER%
        %wsl_cmd% bash -c "cd '%WSL_DIR%' && docker compose --progress=plain --profile '%COMPOSE_PROFILES%' build --no-cache --build-arg PYTHON_VERSION='%py_vers%' --build-arg APP_VERSION='%APP_VERSION%' --build-arg DEVICE_TAG='%DEVICE_TAG%' --build-arg DOCKER_DEVICE_STR=\"%ARG_ESCAPED%\" --build-arg DOCKER_PROGRAMS_STR='%DOCKER_PROGRAMS%' --build-arg CALIBRE_INSTALLER_URL='%DOCKER_CALIBRE_INSTALLER_URL%' --build-arg ISO3_LANG='%ISO3_LANG%'"
    )
	if errorlevel 1 (
		echo Build failed
		endlocal 
		exit /b 1
	)
	if defined wsl_cmd (
		set "env_prefix=DEVICE_TAG=%DEVICE_TAG%"
		if defined hsa_override set "env_prefix=HSA_OVERRIDE_GFX_VERSION=%hsa_override% DEVICE_TAG=%DEVICE_TAG%"
	) else (
		set "env_prefix=set "DEVICE_TAG=%DEVICE_TAG%" &&"
		if defined hsa_override set "env_prefix=set "HSA_OVERRIDE_GFX_VERSION=%hsa_override%" ^&^& set "DEVICE_TAG=%DEVICE_TAG%" ^&^&"
	)
	echo Docker image ready. To run your docker:
	echo Docker Compose:
	echo 	GUI mode:
	echo 		!env_prefix! docker compose --profile %COMPOSE_PROFILES% up --no-log-prefix
	echo 	Headless mode:
	echo   		!env_prefix! docker compose --profile %COMPOSE_PROFILES% run --rm -v "/mnt/c/Users/myname/whatever/custom_voice:/app/custom_voice" %SERVICE% --headless --ebook "/app/ebooks/tests/test_eng.txt" --tts_engine yourtts --language eng --voice "/app/Desktop/myvoice.wav" etc.
) else (
	if "%DOCKER_DESKTOP%"=="1" (
		:: echo Using docker buildx
		:: docker buildx use default
        :: docker buildx build --shm-size=4g --progress=plain --no-cache --platform linux/amd64 --build-arg PYTHON_VERSION="%py_vers%" --build-arg APP_VERSION="%APP_VERSION%" --build-arg DEVICE_TAG="%DEVICE_TAG%" --build-arg DOCKER_DEVICE_STR="%ARG_ESCAPED%" --build-arg DOCKER_PROGRAMS_STR="%DOCKER_PROGRAMS%" --build-arg CALIBRE_INSTALLER_URL="%DOCKER_CALIBRE_INSTALLER_URL%" --build-arg ISO3_LANG="%ISO3_LANG%" -t "%DOCKER_IMG_NAME%" .
		echo Using docker build
		docker build --shm-size=4g --progress=plain --no-cache --build-arg PYTHON_VERSION="%py_vers%" --build-arg APP_VERSION="%APP_VERSION%" --build-arg DEVICE_TAG="%DEVICE_TAG%" --build-arg DOCKER_DEVICE_STR="%ARG_ESCAPED%" --build-arg DOCKER_PROGRAMS_STR="%DOCKER_PROGRAMS%" --build-arg CALIBRE_INSTALLER_URL="%DOCKER_CALIBRE_INSTALLER_URL%" --build-arg ISO3_LANG="%ISO3_LANG%" -t "%DOCKER_IMG_NAME%" .
	) else (
		echo Using docker build into WSL2 %DOCKER_WSL_CONTAINER%
		%wsl_cmd% bash -c "service docker status >/dev/null 2>&1 || service docker start"
		timeout /t 3 /nobreak >nul
		:: buildx builder setup no longer needed with docker build
		:: %wsl_cmd% bash -c "cd '%WSL_DIR%' && docker buildx use wslbuilder 2>/dev/null || docker buildx create --name wslbuilder --use"
		:: if errorlevel 1 (
		:: 	echo Failed to setup buildx builder
		:: 	endlocal 
		:: 	exit /b 1
		:: )
		%wsl_cmd% bash -c "cd '%WSL_DIR%' && docker build --shm-size=4g --progress=plain --no-cache --build-arg PYTHON_VERSION='%py_vers%' --build-arg APP_VERSION='%APP_VERSION%' --build-arg DEVICE_TAG='%DEVICE_TAG%' --build-arg DOCKER_DEVICE_STR='%ARG_ESCAPED%' --build-arg DOCKER_PROGRAMS_STR='%DOCKER_PROGRAMS%' --build-arg CALIBRE_INSTALLER_URL='%DOCKER_CALIBRE_INSTALLER_URL%' --build-arg ISO3_LANG='%ISO3_LANG%' -t '%DOCKER_IMG_NAME%' ."
		if errorlevel 1 (
			echo Build failed
			endlocal 
			exit /b 1
		)
	)
	%wsl_cmd% docker image prune --force
	echo Docker image ready. To run your docker:
	echo GUI mode:
	echo     %wsl_cmd% docker run -v ".\ebooks:/app/ebooks" -v ".\audiobooks:/app/audiobooks" -v ".\models:/app/models" -v ".\voices:/app/voices" -v ".\tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" !cmd_options! --rm -it -p 7860:7860 %DOCKER_IMG_NAME%
	echo Headless mode:
	echo     %wsl_cmd% docker run -v ".\ebooks:/app/ebooks" -v ".\audiobooks:/app/audiobooks" -v ".\models:/app/models" -v ".\voices:/app/voices" -v ".\tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" -v "D:\path\to\custom\voices:/app/custom_voice" !cmd_options! --rm -it -p 7860:7860 %DOCKER_IMG_NAME% --headless --ebook "/app/ebooks/myfile.pdf" [--voice "/app/custom_voice/voice.wav" etc..]
)
if "%DOCKER_DESKTOP%"=="1" (
	set "wsl_cmd=wsl --user root -d %DOCKER_WSL_CONTAINER% --"
)
endlocal
exit /b 0

:::::::::::: END CORE FUNCTIONS

:main
if "%SCRIPT_MODE%"=="%NATIVE%" (
	call :check_path_length
	if errorlevel 1 exit /b 1
)
call :check_python
if errorlevel 1 exit /b 1
if defined ARGS (
	setlocal EnableDelayedExpansion
	for /f "delims=" %%V in ('call "%PY_CMD%" -c "from lib.conf import cli_options; print(' '.join(cli_options))"') do set "VALID_ARGS=%%V"
	for %%A in (%*) do (
		set "ARG=%%~A"
		if "!ARG:~0,2!"=="--" (
			set "FOUND=0"
			for %%V in (!VALID_ARGS!) do (
				if /i "!ARG!"=="%%V" set "FOUND=1"
			)
			if !FOUND! equ 0 (
				echo ERROR: Unknown option "!ARG!"
				exit /b 1
			)
		)
	)
	endlocal
)
if defined arguments.help (
	if /i "%arguments.help%"=="true" (
		call :check_docker
		if "%DOCKER_DESKTOP%"=="0" (
			if "%PODMAN_DESKTOP%"=="0" (
				wsl --user root -d %DOCKER_WSL_CONTAINER% -- which docker >nul 2>&1
				if not errorlevel 1 (
					set DOCKER_IN_WSL=1
				)
			)
		)
		call "%PY_CMD%" -u "%SAFE_SCRIPT_DIR%\app.py" %ARGS%
		goto :eof
	)
) else (
	if not "%SCRIPT_MODE%"=="%FULL_DOCKER%" (
		call :check_uv
		if errorlevel 1 exit /b 1
	)
	if "%SCRIPT_MODE%"=="%BUILD_DOCKER%" (
		if "%DOCKER_DEVICE_STR%"=="" (
			setlocal enabledelayedexpansion
			call :check_wsl
			if errorlevel 1 goto :install_wsl
			call :check_docker
			if errorlevel 1	(
				if not "%DOCKER_MODE%"=="podman" (
					goto :install_docker
				) else (
					goto :failed
				)
			)
			call :check_docker_daemon
			if errorlevel 1 goto :failed
			call :check_device_info %SCRIPT_MODE%
			if errorlevel 1 goto :failed
			if "!DEVICE_TAG!"=="" (
				call :json_get tag
				if errorlevel 1 goto :failed
			)
			if "%PODMAN_DESKTOP%"=="1" (
				podman image exists "localhost/%DOCKER_IMG_NAME%:!DEVICE_TAG!" >nul 2>&1
			) else if "%DOCKER_DESKTOP%"=="1" (
				docker image inspect "%DOCKER_IMG_NAME%:!DEVICE_TAG!" >nul 2>&1
			) else (
				wsl --user root -d %DOCKER_WSL_CONTAINER% -- docker image inspect "%DOCKER_IMG_NAME%:!DEVICE_TAG!" >nul 2>&1
			)
			if not errorlevel 1 (
				echo [STOP] Docker image "%DOCKER_IMG_NAME%:!DEVICE_TAG!" already exists.
				if "%DOCKER_DESKTOP%"=="1" (
					echo To rebuild, first remove it with: docker rmi %DOCKER_IMG_NAME%:!DEVICE_TAG! --force
				) else (
					echo To rebuild, first remove it with: wsl -d %DOCKER_WSL_CONTAINER% -- docker rmi %DOCKER_IMG_NAME%:!DEVICE_TAG! --force
				)
				goto :failed
			)
			call :build_docker_image
			if errorlevel 1 goto :failed
			endlocal
		) else (
			echo The Docker image is only available with a Linux container
		)
	) else if "%SCRIPT_MODE%"=="%NATIVE%" (
		call :check_sitecustomized
		if errorlevel 1 goto :failed
		call :build_gui
		goto :run_app
	) else if "%SCRIPT_MODE%"=="%FULL_DOCKER%" (
		call :check_sitecustomized
		if errorlevel 1 goto :failed
		goto :run_app
	)
)
goto :eof

:run_app
:: out of the block above: PY_CMD is the one check_uv found, and errorlevel the one of app.py, returned to the caller.
:: No call: it parses the line a second time, a percent sign or a caret in --text would change
if "%SCRIPT_MODE%"=="%NATIVE%" (
	uv run --no-project -- "%PY_CMD%" -u "%SAFE_SCRIPT_DIR%\app.py" --script_mode %SCRIPT_MODE% %ARGS%
) else (
	"%PY_CMD%" -u "%SAFE_SCRIPT_DIR%\app.py" --script_mode %SCRIPT_MODE% %ARGS%
)
exit /b %errorlevel%

:failed
echo =============== ebook2audiobook is not correctly installed.
exit /b 1

:quit
set "CODE=%~1"
endlocal
exit /b %CODE%

:restart_script
net session >nul 2>&1
if not errorlevel 1 (
	echo Restarting as normal user %USERNAME%…
	schtasks /create /tn "RestartScript" /tr "cmd /k cd /d \"%SAFE_SCRIPT_DIR%\" & call %APP_FILE% %ARGS%" /sc once /st 00:00 /ru "%USERNAME%" /it /f >nul 2>&1
	schtasks /run /tn "RestartScript" >nul 2>&1
	timeout /t 2 /nobreak >nul
	schtasks /delete /tn "RestartScript" /f >nul 2>&1
	exit 0
)
start "%APP_NAME%" cmd /k "cd /d "%SAFE_SCRIPT_DIR%" & call %APP_FILE% %ARGS%"
exit 0

:restart_script_admin
echo Restarting script as Administrator…
call "%PS_EXE%" %PS_ARGS% -Command "Start-Process -FilePath '%SAFE_SCRIPT_DIR%\%APP_FILE%' -ArgumentList '%ARGS%' -Verb RunAs"
exit

endlocal
pause