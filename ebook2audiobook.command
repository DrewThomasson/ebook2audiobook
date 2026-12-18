#!/usr/bin/env bash
set -euo pipefail
: "${HOME:=$PWD}"
CURRENT_PYVENV=""
SWITCHED_TO_ZSH="${SWITCHED_TO_ZSH:-0}"
if [[ "${OSTYPE:-}" == darwin* && "$SWITCHED_TO_ZSH" -eq 0 && "$(ps -p $$ -o comm= 2>/dev/null || true)" != "zsh" ]]; then
	export SWITCHED_TO_ZSH=1
	exec env zsh "$0" "$@"
fi
if [[ -n "${BASH_SOURCE:-}" ]]; then script_path="${BASH_SOURCE[0]}"
elif [[ -n "${ZSH_VERSION:-}" ]]; then script_path="${(%):-%x}"
else script_path="$0"
fi
case "$(uname -m)" in
	x86_64|amd64)  ARCH="amd64" ;;
	aarch64|arm64) ARCH="arm64" ;;
	*)			 ARCH="$(uname -m)" ;;
esac
export ARCH
export DOCKER_DEFAULT_PLATFORM="linux/${ARCH}"
export BASHRCSOURCED="1"
export SCRIPT_DIR="$(cd "$(dirname "$script_path")" >/dev/null 2>&1 && pwd -P)"
export PYTHONUTF8="1"
export PYTHONIOENCODING="utf-8"
export UV_CACHE_DIR="$SCRIPT_DIR/.uv_cache"
export UV_LINK_MODE="copy"
export TTS_CACHE="$SCRIPT_DIR/models"
export TESSDATA_PREFIX="$SCRIPT_DIR/models/tessdata"
export TMPDIR="$SCRIPT_DIR/run"
export APP_VERSION=$(<"$SCRIPT_DIR/VERSION.txt")
export DEVICE_TAG="${DEVICE_TAG:-}"
export UV_INSTALL_DIR="$HOME/.local/bin"
export PATH="$UV_INSTALL_DIR:${PATH-}"
export PODMAN_DESKTOP="0"
export DOCKER_DESKTOP="0"
export DOCKER_DEVICE_STR=""
export RENDER_GID="${RENDER_GID:-}"
export VIDEO_GID="${VIDEO_GID:-}"
export DEVICE_INFO_STR=""
export HOMEBREW_NO_ENV_HINTS="1"
export SUDO="sudo"
export SETVARS_CALL=""
export ETVARS_ARGS=""
export SETVARS_COMPLETED=""
export TTS_CACHE="$SCRIPT_DIR/models"
export TESSDATA_PREFIX="$SCRIPT_DIR/models/tessdata"
export TMPDIR="$SCRIPT_DIR/run"
NATIVE="native"
BUILD_DOCKER="build_docker"
FULL_DOCKER="full_docker"
MIN_PYTHON_VERSION="3.10"
MAX_PYTHON_VERSION="3.12"
PYTHON_VERSION="$MAX_PYTHON_VERSION"
PYTHON_ENV="python_env"
PY_CMD="python3"
SCRIPT_MODE="$NATIVE"
APP_NAME="ebook2audiobook"
OS_LANG=$(echo "${LANG:-en}" | cut -d_ -f1 | tr '[:upper:]' '[:lower:]')
HOST_PROGRAMS=("cmake" "curl" "pkg-config" "xcb-util-cursor" "calibre" "ffmpeg" "mediainfo" "nodejs" "espeak-ng" "cargo" "rust" "sox" "libsoxr" "tesseract")
DOCKER_PROGRAMS=("curl" "ffmpeg" "mediainfo" "nodejs" "espeak-ng" "sox" "tesseract-ocr") # tesseract-ocr-[lang] and calibre are hardcoded in Dockerfile
DOCKER_MODE=""
DOCKER_IMG_NAME="athomasson2/$APP_NAME"
CALIBRE_INSTALLER_URL="https://download.calibre-ebook.com/linux-installer.sh"
BREW_INSTALLER_URL="https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh"
UV_INSTALLER_URL="https://astral.sh/uv/install.sh"
RUST_INSTALLER_URL="https://sh.rustup.rs"
INSTALLED_LOG="$SCRIPT_DIR/.installed"
UNINSTALLER="$SCRIPT_DIR/uninstall.sh"
WGET="$(command -v wget 2>/dev/null || true)"
typeset -A arguments=() # associative array
typeset -a programs_missing=() # indexed array
PACK_MGR=""
PACK_MGR_OPTIONS=""
BUILD_NAME=""
ISO3_LANG="eng"

ARGS=("$@")

# Parse arguments
while (( $# > 0 )); do
	case "$1" in
		--*)
			key="${1#--}"
			if (( $# > 1 )) && [[ "$2" != --* ]]; then arguments[$key]=$2; shift 2; continue
			else arguments[$key]=true; shift; continue; fi ;;
		*) echo "Unknown option: $1"; exit 1 ;;
	esac
done

if [[ -n "${arguments[script_mode]+exists}" ]]; then
	if [[ "${arguments[script_mode]}" == "$BUILD_DOCKER" || "${arguments[script_mode]}" == "$FULL_DOCKER" || "${arguments[script_mode]}" == "$NATIVE" ]]; then SCRIPT_MODE="${arguments[script_mode]}"
	else echo "Error: Invalid script mode argument: ${arguments[script_mode]}"; exit 1; fi
elif [[ "${IN_DOCKER:-}" == "1" ]]; then
	# inside the image (IN_DOCKER from the Dockerfile) a bare launch, e.g. "docker exec <container> ./e2a.sh --headless …",
	# runs the image's own install as the entrypoint does. native built a second install in python_env: host programs
	# through sudo (absent from the image) and a fresh device detection, which ignored the image's device
	SCRIPT_MODE="$FULL_DOCKER"
	echo "Running inside the $APP_NAME image: --script_mode $FULL_DOCKER" >&2
fi

if [[ "$SCRIPT_MODE" == "$BUILD_DOCKER" ]]; then
	if [[ -n "${ZSH_VERSION:-}" ]]; then
		for key in ${(k)arguments}; do
			if [[ "$key" != "script_mode" && "$key" != "docker_device" && "$key" != "docker_mode" ]]; then
				echo "Error: when --script_mode is $BUILD_DOCKER, only --docker_device or --docker_mode are allowed. Invalid: --$key"; exit 1
			fi
		done
	else
		for key in "${!arguments[@]}"; do
			if [[ "$key" != "script_mode" && "$key" != "docker_device" && "$key" != "docker_mode" ]]; then
				echo "Error: when --script_mode is $BUILD_DOCKER, only --docker_device or --docker_mode are allowed. Invalid: --$key"; exit 1
			fi
		done
	fi
	if [[ -n "${arguments[docker_mode]+exists}" ]]; then
		DOCKER_MODE="${arguments[docker_mode]}"
		if [[ "$DOCKER_MODE" != "podman" && "$DOCKER_MODE" != "compose" ]]; then
			if [[ "$DOCKER_MODE" == "" ]]; then echo "Error: --docker_mode has no value!"
			else echo "Error: --docker_mode accepts only podman or compose as value"; fi
			exit 1
		fi
	fi
	if [[ -n "${arguments[docker_device]+exists}" ]]; then
		DOCKER_DEVICE_STR="${arguments[docker_device]}"
		if [[ "$DOCKER_DEVICE_STR" == "" ]]; then echo "Error: --docker_device has no value!"; exit 1; fi
	fi
fi

# root (a container, an LXC, a root shell) installs directly: sudo is often not even installed there
[[ "${OSTYPE-}" != darwin* && "$SCRIPT_MODE" != "$BUILD_DOCKER" && "$(id -u)" -ne 0 ]] && SUDO="sudo" || SUDO=""
[[ "${OSTYPE-}" == darwin* ]] && SHELL_NAME="zsh" || SHELL_NAME="bash"
cd "$SCRIPT_DIR"
if [[ "$SCRIPT_MODE" == "$FULL_DOCKER" ]]; then USER="${USER:-root}"; HOME="${HOME:-/root}"; SUDO=""; fi
if [[ ! -f "$INSTALLED_LOG" && "$SCRIPT_MODE" != "$BUILD_DOCKER" ]]; then touch "$INSTALLED_LOG"; fi

######## check if the user is part of the read/write group
# root reads and writes every folder whatever its group, and has no sudo to call in most containers
if [[ -n "${arguments[headless]+exists}" && ! -n "${arguments[script_mode]+exists}" && "$SCRIPT_MODE" == "$NATIVE" && "$(id -u)" -ne 0 ]]; then
	PUBLIC_DIRS=("$SCRIPT_DIR/tmp" "$SCRIPT_DIR/models" "$SCRIPT_DIR/audiobooks")
	if [[ "$OSTYPE" == "darwin"* ]]; then APP_GROUP=$(stat -f '%Sg' "$SCRIPT_DIR")
	else APP_GROUP=$(stat -c '%G' "$SCRIPT_DIR"); fi
	user_in_group() {
		if [[ -n "${USER:-}" ]]; then id -nG "$USER" 2>/dev/null | tr ' ' '\n' | grep -qx "$1"
		else return 1; fi
	}
	if [[ -n "${USER:-}" ]] && ! user_in_group "$APP_GROUP"; then
		echo "Adding $USER to group $APP_GROUP (requires sudo)…"
		if [[ "$OSTYPE" == "darwin"* ]]; then
			sudo dseditgroup -o edit -a "$USER" -t user "$APP_GROUP"
			echo "Group added. Please restart your terminal and re-run:"
			echo "  $0 $*"
			exit 0
		else
			sudo usermod -aG "$APP_GROUP" "$USER"
			exec sg "$APP_GROUP" -c "exec $(printf '%q ' "$BASH" "$SCRIPT_DIR/$(basename "$script_path")" "${ARGS[@]}")"
		fi
	fi
fi

if [[ -n "${arguments[version]+exists}" ]]; then echo "v${APP_VERSION}"; exit 0; fi

############### FUNCTIONS ##############

###### DESKTOP APP
has_no_display() {
	if [[ "${OSTYPE:-}" == darwin* ]]; then
		if pgrep -x WindowServer >/dev/null 2>&1 && [[ "$(launchctl managername 2>/dev/null)" == "Aqua" ]]; then return 0
		else return 1; fi
	else
		if [[ -n "${SSH_CONNECTION-}" || -n "${SSH_CLIENT-}" || -n "${SSH_TTY-}" ]]; then return 1; fi
		if [[ -z "${DISPLAY-}" && -z "${WAYLAND_DISPLAY-}" ]]; then return 1; fi
		if pgrep -x vncserver >/dev/null 2>&1 || pgrep -x Xvnc >/dev/null 2>&1 || pgrep -x x11vnc >/dev/null 2>&1 || pgrep -x Xtightvnc >/dev/null 2>&1 || pgrep -x Xtigervnc >/dev/null 2>&1 || pgrep -x Xrealvnc >/dev/null 2>&1; then return 0; fi
		if pgrep -x gnome-shell >/dev/null 2>&1 || pgrep -x plasmashell >/dev/null 2>&1 || pgrep -x xfce4-session >/dev/null 2>&1 || pgrep -x cinnamon >/dev/null 2>&1 || pgrep -x mate-session >/dev/null 2>&1 || pgrep -x lxsession >/dev/null 2>&1 || pgrep -x openbox >/dev/null 2>&1 || pgrep -x i3 >/dev/null 2>&1 || pgrep -x sway >/dev/null 2>&1 || pgrep -x hyprland >/dev/null 2>&1 || pgrep -x wayfire >/dev/null 2>&1 || pgrep -x river >/dev/null 2>&1 || pgrep -x fluxbox >/dev/null 2>&1; then return 0; fi
		return 1
	fi
}

open_desktop_app() {
	(
		host=127.0.0.1; port=7860; url="http://$host:$port/"; timeout=120
		start_time=$(date +%s)
		while ! nc -z "$host" "$port" >/dev/null 2>&1; do
			sleep 1; elapsed=$(( $(date +%s) - start_time ))
			if [[ "$elapsed" -ge "$timeout" ]]; then exit 0; fi
		done
		if [[ "${OSTYPE-}" == darwin* ]]; then open "$url" >/dev/null 2>&1 &
		elif command -v xdg-open >/dev/null 2>&1; then xdg-open "$url" >/dev/null 2>&1 &
		elif command -v gio >/dev/null 2>&1; then gio open "$url" >/dev/null 2>&1 &
		elif command -v x-www-browser >/dev/null 2>&1; then x-www-browser "$url" >/dev/null 2>&1 &
		else echo "No method found to open the default web browser." >&2; fi
		exit 0
	) &
}

mac_app() {
	local APP_BUNDLE="$HOME/Applications/$APP_NAME.app"
	local CONTENTS="$APP_BUNDLE/Contents"
	local MACOS="$CONTENTS/MacOS"
	local RESOURCES="$CONTENTS/Resources"
	local DESKTOP_DIR="$(osascript -e 'POSIX path of (path to desktop folder)' 2>/dev/null | sed 's:/$::')"
	local DESKTOP_SHORTCUT="$DESKTOP_DIR/$APP_NAME"
	local ICON_PATH="$SCRIPT_DIR/tools/icons/mac/appIcon.icns"
	local OPEN_DESKTOP_APP_DEF=$(typeset -f open_desktop_app)
	local ESCAPED_APP_ROOT=$(printf '%q' "$SCRIPT_DIR")
	if [[ -d "$APP_BUNDLE" ]]; then open_desktop_app; return 0; fi
	[[ -d "$HOME/Applications" ]] || mkdir "$HOME/Applications"
	if [[ ! -d "$MACOS" || ! -d "$RESOURCES" ]]; then mkdir -p "$MACOS" "$RESOURCES"; fi
	cat > "$MACOS/$APP_NAME" << EOF
#!/bin/zsh
$OPEN_DESKTOP_APP_DEF
open_desktop_app
osascript -e '
tell application "Terminal"
	do script "cd \"${ESCAPED_APP_ROOT}\" && ./ebook2audiobook.sh"
	activate
end tell
'
EOF
	chmod +x "$MACOS/$APP_NAME"
	cp "$ICON_PATH" "$RESOURCES/AppIcon.icns"
	cat > "$CONTENTS/Info.plist" << 'PLIST'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>CFBundleDevelopmentRegion</key><string>en</string>
	<key>CFBundleExecutable</key><string>ebook2audiobook</string>
	<key>CFBundleIdentifier</key><string>com.local.ebook2audiobook</string>
	<key>CFBundleInfoDictionaryVersion</key><string>6.0</string>
	<key>CFBundleName</key><string>ebook2audiobook</string>
	<key>CFBundlePackageType</key><string>APPL</string>
	<key>CFBundleShortVersionString</key><string>1.0</string>
	<key>CFBundleVersion</key><string>1</string>
	<key>LSMinimumSystemVersion</key><string>10.9</string>
	<key>NSPrincipalClass</key><string>NSApplication</string>
	<key>CFBundleIconFile</key><string>AppIcon</string>
</dict>
</plist>
PLIST
	ln -sf "$APP_BUNDLE" "$DESKTOP_SHORTCUT"
	echo -e "Next launch in GUI mode you just need to double click on the desktop shortcut or go to the launchpad and click on ebook2audiobook icon."
	open_desktop_app
}

linux_app() {
	local MENU_ENTRY="$HOME/.local/share/applications/$APP_NAME.desktop"
	local DESKTOP_DIR="$(xdg-user-dir DESKTOP 2>/dev/null || echo "$HOME/Desktop")"
	local DESKTOP_SHORTCUT="$DESKTOP_DIR/$APP_NAME.desktop"
	local ICON_PATH="$SCRIPT_DIR/tools/icons/linux/appIcon"
	# E2A_NO_DESKTOP_ENTRY=1: a package (nix) ships its own menu entry running its own command, this one would
	# start the launcher outside of it
	if [[ -f "$MENU_ENTRY" || "${E2A_NO_DESKTOP_ENTRY:-0}" == "1" ]]; then open_desktop_app; return 0; fi
	mkdir -p "$HOME/.local/share/applications"
	cat > "$MENU_ENTRY" <<EOF
[Desktop Entry]
Type=Application
Name=ebook2audiobook
Exec=$SCRIPT_DIR/ebook2audiobook.sh
Icon=$ICON_PATH
Terminal=true
Categories=Utility;
EOF
	chmod +x "$MENU_ENTRY"
	mkdir -p "$HOME/Desktop" 2>&1 > /dev/null
	cp "$MENU_ENTRY" "$DESKTOP_SHORTCUT"
	chmod +x "$DESKTOP_SHORTCUT"
	if command -v update-desktop-database >/dev/null 2>&1; then update-desktop-database ~/.local/share/applications >/dev/null 2>&1; fi
	echo -e "Next launch in GUI mode you just need to double click on the desktop shortcut or go to menu entry and click on ebook2audiobook icon."
	open_desktop_app
}

check_desktop_app() {
	if [[ " ${ARGS[*]} " == *" --headless "* ]] || ! has_no_display; then return 0; fi
	if [[ "${OSTYPE-}" == darwin* ]]; then mac_app
	elif [[ "${OSTYPE-}" == linux* ]]; then linux_app; fi
	return 0
}
#################

get_iso3_lang() {
	case "$1" in
		en) echo "eng" ;; fr) echo "fra" ;; de) echo "deu" ;; it) echo "ita" ;; es) echo "spa" ;; pt) echo "por" ;; ar) echo "ara" ;; tr) echo "tur" ;; ru) echo "rus" ;; bn) echo "ben" ;; zh) echo "chi_sim" ;; fa) echo "fas" ;; hi) echo "hin" ;; hu) echo "hun" ;; id) echo "ind" ;; jv) echo "jav" ;; ja) echo "jpn" ;; ko) echo "kor" ;; pl) echo "pol" ;; sv) echo "swe" ;; ta) echo "tam" ;; te) echo "tel" ;; yo) echo "yor" ;; *) echo "eng" ;;
	esac
}

check_path_length() {
	# piper-tts bundles espeak-ng 1.52, which opens its data folder from a path of 159 bytes at most: past it piper
	# stops with "Error processing file '.../phontab'". That folder sits 61 bytes below SCRIPT_DIR, so SCRIPT_DIR is
	# 98 bytes at most (a non-ASCII character takes 2 to 4). Checked at every start, before anything is installed:
	# an installed folder stops too, piper would fail there in the middle of a conversion. Moved, it keeps its
	# python_env (check_uv adopts it) and its models
	local espeak_data="$SCRIPT_DIR/$PYTHON_ENV/lib/python$PYTHON_VERSION/site-packages/piper/espeak-ng-data"
	local max_bytes=159
	local data_bytes root_bytes max_root_bytes
	data_bytes="$(printf '%s' "$espeak_data" | wc -c | tr -d '[:space:]')"
	if (( data_bytes <= max_bytes )); then return 0; fi
	root_bytes="$(printf '%s' "$SCRIPT_DIR" | wc -c | tr -d '[:space:]')"
	max_root_bytes=$(( max_bytes - data_bytes + root_bytes ))
	echo -e "\e[31m=============== Error: the path of this ebook2audiobook folder is too long: $root_bytes bytes, $max_root_bytes at most (a non-ASCII character takes 2 to 4).\e[0m"
	echo "  $SCRIPT_DIR"
	echo "The piper engine cannot read its espeak-ng data from a longer path:"
	echo "move this folder to a shorter path, then with a pip, pipx or Nix install set E2A_HOME to its new path."
	return 1
}

check_python() {
	if [[ "$SCRIPT_MODE" != "$FULL_DOCKER" ]] && ! command -v uv &>/dev/null; then
		echo -e "\e[33mDownloading uv installer…\e[0m"
		if command -v curl &>/dev/null; then curl -LsSf "$UV_INSTALLER_URL" | sh
		elif [[ -n "$WGET" ]]; then $WGET -qO- "$UV_INSTALLER_URL" | sh
		else echo -e "\e[31m=============== uv installation needs curl or wget.\e[0m"; return 1; fi
		export PATH="$UV_INSTALL_DIR:$PATH"
		if ! command -v uv &>/dev/null; then echo -e "\e[31m=============== uv installation failed.\e[0m"; return 1; fi
		echo -e "\e[32m=============== uv OK! ===============\e[0m"
		if ! grep -iqFx "uv" "$INSTALLED_LOG"; then echo "uv" >> "$INSTALLED_LOG"; fi
	fi
	######## native + build_docker host: python comes from uv (installed in uv's own dir), the OS python is never used
	if [[ "$SCRIPT_MODE" == "$NATIVE" || ( "$SCRIPT_MODE" == "$BUILD_DOCKER" && -z "$DOCKER_DEVICE_STR" ) ]]; then
		if [[ "$SCRIPT_MODE" == "$NATIVE" ]]; then
			model="other"
			if [[ -r /proc/device-tree/model ]]; then
				model="$(tr -d '\0' </proc/device-tree/model 2>/dev/null | tr 'A-Z' 'a-z' || true)"
			fi
			# python per device, as DeviceInstaller.check_pyvenv: jetson MIN (cp310 wheels only), every other device MAX
			if [[ "$model" == *jetson* ]]; then PYTHON_VERSION="$MIN_PYTHON_VERSION"; else PYTHON_VERSION="$MAX_PYTHON_VERSION"; fi
		fi
		if ! uv python find --system --python-preference only-managed "$PYTHON_VERSION" &>/dev/null; then
			echo -e "\e[33mInstalling python $PYTHON_VERSION via uv…\e[0m"
			uv python install "$PYTHON_VERSION" || return 1
		fi
		PY_CMD="$(uv python find --system --python-preference only-managed "$PYTHON_VERSION" 2>/dev/null)"
		if [[ -z "$PY_CMD" || ! -x "$PY_CMD" ]]; then echo -e "\e[31m=============== python $PYTHON_VERSION from uv cannot be resolved.\e[0m"; return 1; fi
		return 0
	fi
	######## full_docker + build_docker inside the image: the image python is the install target, nothing to fetch
	if ! command -v $PY_CMD &>/dev/null; then echo 'Python is not installed.'; return 1; fi
	if [[ "$SCRIPT_MODE" != "$NATIVE" ]]; then
		local installed_version
		installed_version=$($PY_CMD --version 2>&1 | awk '{print $2}')
		local IFS='.'
		read -r ins_major ins_minor ins_patch <<< "$installed_version"
		read -r req_major req_minor req_patch <<< "$MIN_PYTHON_VERSION"
		ins_patch="${ins_patch%%[!0-9]*}"; ins_patch="${ins_patch:-0}"
		req_patch="${req_patch%%[!0-9]*}"; req_patch="${req_patch:-0}"
		if [ "$ins_major" -lt "$req_major" ] || [ "$ins_major" -eq "$req_major" -a "$ins_minor" -lt "$req_minor" ] || [ "$ins_major" -eq "$req_major" -a "$ins_minor" -eq "$req_minor" -a "$ins_patch" -lt "$req_patch" ]; then
			echo "Python $installed_version found but $MIN_PYTHON_VERSION or higher is required."
			return 1
		fi
	fi
	return 0
}

has_libsoxr() {
	if [[ "${OSTYPE-}" == darwin* ]]; then
		# the paths audiocpp_server looks in on macOS: brew on Apple Silicon, brew on Intel / Rosetta
		[[ -f /opt/homebrew/lib/libsoxr.dylib || -f /usr/local/lib/libsoxr.dylib ]]
		return
	fi
	# Linux: libsoxr.so.0 by name, so from the loader's cache (glibc), else from musl's default folders (no cache there)
	local cache lib
	cache="$(PATH="$PATH:/sbin:/usr/sbin" ldconfig -p 2>/dev/null)"
	if [[ -n "$cache" ]]; then
		grep -q 'libsoxr\.so\.0' <<< "$cache"
		return
	fi
	for lib in /lib/libsoxr.so.0 /usr/local/lib/libsoxr.so.0 /usr/lib/libsoxr.so.0; do
		[[ -e "$lib" ]] && return 0
	done
	return 1
}

libsoxr_pkg() {
	# the libsoxr package of this machine's package manager, picked in install_programs' order; empty: unknown name
	# (Unraid), not checked
	if [[ "${OSTYPE-}" == darwin* ]]; then echo "libsoxr"
	elif command -v emerge &>/dev/null; then echo "media-libs/soxr"
	elif command -v dnf &>/dev/null || command -v yum &>/dev/null; then echo "soxr"
	elif command -v zypper &>/dev/null; then echo "libsoxr0"
	elif command -v pacman &>/dev/null; then echo "libsoxr"
	elif command -v apt-get &>/dev/null; then echo "libsoxr0"
	elif [[ -f /etc/unraid-version ]] || command -v installplg &>/dev/null; then echo ""
	elif command -v apk &>/dev/null; then echo "soxr"
	else echo ""; fi
}

check_required_programs() {
	local programs=("$@")
	programs_missing=()
	for program in "${programs[@]}"; do
		local pkg="$program"
		local bin="$program"
		[[ "$program" == "nodejs" ]] && bin="node"
		[[ "$program" == "rust" ]] && bin="rustc"
		if [[ "$program" == "tesseract" || "$program" == "tesseract-ocr" ]]; then
			bin="tesseract"
			if command -v zypper >/dev/null 2>&1 || command -v apt-get >/dev/null 2>&1 || command -v apk >/dev/null 2>&1; then pkg="tesseract-ocr"
			else pkg="$program"; fi
		elif [[ "$program" == "xcb-util-cursor" ]]; then
			bin=""
			if [[ "${OSTYPE-}" != darwin* ]]; then
				if command -v apt-get >/dev/null 2>&1 || command -v zypper >/dev/null 2>&1; then pkg="libxcb-cursor0"
				elif command -v apk >/dev/null 2>&1; then pkg="xcb-util-cursor"
				else pkg="$program"; fi
				check_xcb=$(PATH="$PATH:/sbin:/usr/sbin" ldconfig -p 2>/dev/null | grep libxcb-cursor)
				if [[ "$check_xcb" == "" ]]; then echo -e "\e[33m$pkg is not installed.\e[0m"; programs_missing+=("$pkg"); fi
			fi
		elif [[ "$program" == "libsoxr" ]]; then
			# no binary: audiocpp_server (Seed-VC, every audio.cpp engine) dlopens it at runtime, on macOS from brew's lib
			# folders only, and falls back to a slower sinc resampler with a warning on each sentence. brew's ffmpeg no longer
			# pulls it in; on Linux the distro's ffmpeg does (libswresample), a static ffmpeg does not. Windows: soxr.dll comes
			# with e2a's audiocpp_server package (VoiceConversion.install_soxr)
			bin=""
			pkg="$(libsoxr_pkg)"
			if [[ -n "$pkg" ]] && ! has_libsoxr; then echo -e "\e[33m$pkg is not installed.\e[0m"; programs_missing+=("$pkg"); fi
		fi
		if [[ "$bin" != "" ]]; then
			if ! command -v "$bin" &>/dev/null; then echo -e "\e[33m$pkg is not installed.\e[0m"; programs_missing+=("$pkg"); fi
		fi
	done
	(( ${#programs_missing[@]} == 0 ))
}

install_programs() {
	if [[ "${OSTYPE-}" == darwin* ]]; then
		echo -e "\e[33mInstalling required programs…\e[0m"
		PACK_MGR="brew install --force"
		if ! command -v brew &> /dev/null; then
			echo -e "\e[33mHomebrew is not installed. Installing Homebrew…\e[0m"
			/usr/bin/env bash -c "$(curl -fsSL $BREW_INSTALLER_URL)"
			# the installer puts brew in /opt/homebrew on Apple Silicon, /usr/local on Intel and under Rosetta (uname -m, as ARCH)
			local brew_bin="/usr/local/bin/brew"
			[[ "$ARCH" == "arm64" ]] && brew_bin="/opt/homebrew/bin/brew"
			echo >> $HOME/.zprofile
			echo "eval \"\$($brew_bin shellenv)\"" >> $HOME/.zprofile
			eval "$($brew_bin shellenv)"
			if ! grep -iqFx "homebrew" "$INSTALLED_LOG"; then echo "homebrew" >> "$INSTALLED_LOG"; fi
		fi
		if ! brew list --versions llvm@15 >/dev/null 2>&1; then
			echo "Installing llvm@15 (required for numba/llvmlite on macOS)"
			brew install llvm@15
			export LLVM_DIR="$(brew --prefix llvm@15)/lib/cmake/llvm"
			export PATH="$(brew --prefix llvm@15)/bin:$PATH"
		fi
	else
		if [[ "$SUDO" == "sudo" ]]; then
			if ! command -v sudo &>/dev/null; then
				echo -e "\e[31m=============== sudo is not installed: run this script as root, or install sudo, or install manually: ${programs_missing[*]}\e[0m"
				return 1
			fi
			echo -e "\e[33mInstalling required programs. NOTE: you must have 'sudo' priviliges to install ebook2audiobook.\e[0m"
		fi
		local PACK_MGR_OPTIONS=""
		if command -v emerge &> /dev/null; then PACK_MGR="emerge"
		elif command -v dnf &> /dev/null; then PACK_MGR="dnf install"; PACK_MGR_OPTIONS="-y"
		elif command -v yum &> /dev/null; then PACK_MGR="yum install"; PACK_MGR_OPTIONS="-y"
		elif command -v zypper &> /dev/null; then PACK_MGR="zypper install"; PACK_MGR_OPTIONS="-y"
		elif command -v pacman &> /dev/null; then PACK_MGR="pacman -Sy --noconfirm"
		elif command -v apt-get &> /dev/null; then $SUDO apt-get update; PACK_MGR="apt-get install"; PACK_MGR_OPTIONS="-y"
		elif [[ -f /etc/unraid-version ]] || command -v installplg &>/dev/null; then
			if ! command -v un-get &>/dev/null; then
				echo "  → Installing un-get plugin…"
				installplg ./ext/app/un-get.plg
				mkdir -p /boot/config/plugins/un-get
				cat > /boot/config/plugins/un-get/sources.list <<EOF
https://slackware.uk/slackware/slackware64-current/
https://slackware.uk/people/shinji257/unraid7/
EOF
				sleep 8
			fi
			PACK_MGR="un-get install"
		elif command -v apk &>/dev/null; then PACK_MGR="apk add"
		else echo "Cannot recognize your applications package manager. Please install the required applications manually."; return 1; fi
	fi
	if [[ -z "$WGET" ]]; then
		echo -e "\e[33m wget is missing! trying to install it… \e[0m"
		result=$(eval "$SUDO $PACK_MGR wget $PACK_MGR_OPTIONS" 2>&1)
		result_code=$?
		if [[ $result_code -eq 0 ]]; then WGET="$(command -v wget 2>/dev/null || true)"
		else echo "Cannot 'wget'. Please install 'wget' manually."; return 1; fi
	fi
	for program in "${programs_missing[@]}"; do
		if [[ "$program" == "calibre" ]]; then
			if command -v $program >/dev/null 2>&1; then echo -e "\e[32m=============== Calibre OK! ===============\e[0m"
			else
				echo -e "\e[33mInstalling Calibre…\e[0m"
				if [[ "${OSTYPE-}" == darwin* ]]; then eval "$PACK_MGR --cask calibre"
				else
					tmp="$(mktemp)"
					$WGET -nv -O "$tmp" "$CALIBRE_INSTALLER_URL" || return 1
					if [[ "$SUDO" == "sudo" ]]; then $SUDO env PATH="$(dirname "$PY_CMD"):$PATH" sh "$tmp"; else PATH="$(dirname "$PY_CMD"):$PATH" sh "$tmp"; fi
					rm -f "$tmp"
				fi
				eval "$SUDO $PACK_MGR $program $PACK_MGR_OPTIONS"
				if command -v $program >/dev/null 2>&1; then echo -e "\e[32m=============== $program OK! ===============\e[0m"
				else echo -e "\e[31m=============== $program failed.\e[0m"; fi
			fi
		elif [[ "$program" == "rust" || "$program" == "rustc" ]]; then
			RUSTUP_TMP="$(mktemp)"
			curl -fL "$RUST_INSTALLER_URL" -o "$RUSTUP_TMP" || return 1
			sh "$RUSTUP_TMP" -y
			rm -f "$RUSTUP_TMP"
			if [[ -f "$HOME/.cargo/env" ]]; then source "$HOME/.cargo/env"; fi
			# the binary is rustc: 'rust' never resolves, so a working rustup install reported "rust failed"
			if command -v rustc &>/dev/null; then echo -e "\e[32m=============== $program OK! ===============\e[0m"
			else echo -e "\e[31m=============== $program failed.\e[0m"; fi
		elif [[ "$program" == "tesseract" || "$program" == "tesseract-ocr" ]]; then
			eval "$SUDO $PACK_MGR $program $PACK_MGR_OPTIONS"
			if command -v tesseract >/dev/null 2>&1; then
				echo -e "\e[32m=============== $program OK! ===============\e[0m"
				ISO3_LANG="$(get_iso3_lang "${OS_LANG:-en}")"
				echo "Detected system language: $OS_LANG → installing Tesseract OCR language: $ISO3_LANG"
				langpack=""
				if command -v brew &> /dev/null; then langpack="tesseract-lang-$ISO3_LANG"
				elif command -v apt-get &>/dev/null; then langpack="tesseract-ocr-$ISO3_LANG"
				elif command -v dnf &>/dev/null || command -v yum &>/dev/null; then langpack="tesseract-langpack-$ISO3_LANG"
				elif command -v zypper &>/dev/null; then langpack="tesseract-ocr-$ISO3_LANG"
				elif command -v pacman &>/dev/null; then langpack="tesseract-data-$ISO3_LANG"
				elif command -v apk &>/dev/null; then langpack="tesseract-ocr-$ISO3_LANG"
				else echo "Cannot recognize your applications package manager. Please install the required applications manually."; return 1; fi
				if [[ -n "$langpack" ]]; then
					eval "$SUDO $PACK_MGR $langpack $PACK_MGR_OPTIONS"
					if tesseract --list-langs | grep -q "$ISO3_LANG"; then echo "Tesseract OCR language '$ISO3_LANG' successfully installed."
					else echo "Tesseract OCR language '$ISO3_LANG' not installed properly."; fi
				fi
			else echo -e "\e[31m=============== $program failed.\e[0m"; fi
		elif [[ "$program" == "libxcb-cursor0" || "$program" == "xcb-util-cursor" ]]; then
			eval "$SUDO $PACK_MGR $program $PACK_MGR_OPTIONS"
			check_xcb=$(PATH="$PATH:/sbin:/usr/sbin" ldconfig -p 2>/dev/null | grep libxcb-cursor)
			if [[ "$check_xcb" != "" ]]; then echo -e "\e[32m=============== $program OK! ===============\e[0m"
			else echo -e "\e[31m=============== $program failed.\e[0m"; fi
		elif [[ -n "$program" && "$program" == "$(libsoxr_pkg)" ]]; then
			eval "$SUDO $PACK_MGR $program $PACK_MGR_OPTIONS"
			if has_libsoxr; then echo -e "\e[32m=============== $program OK! ===============\e[0m"
			else echo -e "\e[31m=============== $program failed.\e[0m"; fi
		elif [[ "$program" == "nodejs" ]]; then
			eval "$SUDO $PACK_MGR $program $PACK_MGR_OPTIONS"
			if command -v node >/dev/null 2>&1; then echo -e "\e[32m=============== $program OK! ===============\e[0m"
			else echo -e "\e[31m=============== $program failed.\e[0m"; fi
		else
			eval "$SUDO $PACK_MGR $program $PACK_MGR_OPTIONS"
			if command -v $program >/dev/null 2>&1; then echo -e "\e[32m=============== $program OK! ===============\e[0m"
			else echo -e "\e[31m=============== $program failed.\e[0m"; fi
		fi
	done
	if check_required_programs "${HOST_PROGRAMS[@]}"; then return 0
	else echo "Some programs didn't install successfuly, please report the log to the support"; return 1; fi
}

check_uv() {
	if [[ "$SCRIPT_MODE" == "$NATIVE" ]]; then
		if [[ -d "$SCRIPT_DIR/$PYTHON_ENV" ]]; then
			if [[ ! -f "$SCRIPT_DIR/$PYTHON_ENV/pyvenv.cfg" ]]; then
				echo -e "\e[33m$PYTHON_ENV is not a virtualenv — removing…\e[0m"
				rm -rf "$SCRIPT_DIR/$PYTHON_ENV"
			elif [[ "$(sed -n -E 's/^(version_info|version)[[:space:]]*=[[:space:]]*([0-9]+\.[0-9]+).*/\2/p' "$SCRIPT_DIR/$PYTHON_ENV/pyvenv.cfg" | head -n 1)" != "$PYTHON_VERSION" ]]; then
				# another python than PYTHON_VERSION (e.g. 3.11 from an older install): --allow-existing below would swap the
				# interpreter but keep the packages in the old lib/pythonX.Y and the .provisioned marker, leaving an empty venv
				# that is never reprovisioned. Recreate it: provisioning then installs the wheels matching PYTHON_VERSION
				echo -e "\e[33m$PYTHON_ENV is not python $PYTHON_VERSION — removing and recreating…\e[0m"
				rm -rf "$SCRIPT_DIR/$PYTHON_ENV"
			elif ! uv venv "$SCRIPT_DIR/$PYTHON_ENV" --python "$PY_CMD" --allow-existing >/dev/null 2>&1; then
				echo -e "\e[33m$PYTHON_ENV is inconsistent — removing and recreating…\e[0m"
				rm -rf "$SCRIPT_DIR/$PYTHON_ENV"
			fi
		fi
		if [[ ! -d "$SCRIPT_DIR/$PYTHON_ENV" ]]; then
			echo -e "\e[33mCreating ./$PYTHON_ENV with python $PYTHON_VERSION…\e[0m"
			chmod -R 775 "$SCRIPT_DIR/audiobooks" "$SCRIPT_DIR/tmp" "$SCRIPT_DIR/models" 2>/dev/null || true
			chmod g+s "$SCRIPT_DIR/audiobooks" "$SCRIPT_DIR/tmp" "$SCRIPT_DIR/models" 2>/dev/null || true
			uv venv "$SCRIPT_DIR/$PYTHON_ENV" --python "$PY_CMD" || return 1
		fi
		######## uv + python ready, OS programs next (venv not on PATH yet, PY_CMD still uv's python), then device/python packages
		check_required_programs "${HOST_PROGRAMS[@]}" || install_programs || return 1
		PY_CMD="$SCRIPT_DIR/$PYTHON_ENV/bin/python3"
		export VIRTUAL_ENV="$SCRIPT_DIR/$PYTHON_ENV"
		export PATH="$VIRTUAL_ENV/bin:$PATH"
		if [[ ! -f "$SCRIPT_DIR/$PYTHON_ENV/.provisioned" ]]; then
			if [[ "${OSTYPE-}" != darwin* && "$model" == *jetson* ]]; then
				uv pip install --python "$SCRIPT_DIR/$PYTHON_ENV/bin/python" gfortran 2>/dev/null || true
			fi
			DEVICE_INFO_STR="$(check_device_info "$SCRIPT_MODE")"
			if [[ -z "$DEVICE_INFO_STR" ]]; then echo "check_device_info() error: result is empty"; return 1; fi
			install_device_packages "$DEVICE_INFO_STR" || return 1
			install_python_packages || return 1
			echo "$APP_VERSION" > "$SCRIPT_DIR/$PYTHON_ENV/.provisioned"
		fi
	fi
	return 0
}

check_docker() {
	if [[ "$DOCKER_MODE" == "podman" ]]; then
		if command -v podman-compose &> /dev/null; then PODMAN_DESKTOP="1"; return 0; fi
		echo -e "\e[31m=============== Podman is not installed.\e[0m"; return 1
	fi
	if command -v docker &> /dev/null; then DOCKER_DESKTOP="1"; return 0; fi
	echo -e "\e[31m=============== Docker is not installed.\e[0m"; return 1
}

install_python_packages() {
	echo "Installing python dependencies…"
	PYTHONPATH="$SCRIPT_DIR" "$PY_CMD" -c "import sys; from lib.classes.device_installer import DeviceInstaller; device = DeviceInstaller(); sys.exit(device.install_python_packages())"
	return $?
}

check_device_info() {
	local ARG="$1"
	$PY_CMD - << EOF
from lib.classes.device_installer import DeviceInstaller
device = DeviceInstaller()
result = device.check_device_info("$ARG")
if result:
	print(result)
	raise SystemExit(0)
raise SystemExit(1)
EOF
}

json_get() {
	local key="$1"
	echo "$DEVICE_INFO_STR" | $PY_CMD -c "
import sys, json
data = json.load(sys.stdin)
print(data['$key'])
"
}

install_device_packages() {
	local ARG="$1"
	"$PY_CMD" - "$ARG" << 'EOF'
import sys,json
from lib.classes.device_installer import DeviceInstaller
device = DeviceInstaller()
data = sys.argv[1]
exit_code = device.install_device_packages(data)
sys.exit(exit_code)
EOF
}

check_sitecustomized() {
	local src_pyfile="$SCRIPT_DIR/components/sitecustomize.py"
	local site_packages_path=$("$PY_CMD" -c "import sysconfig;print(sysconfig.get_paths()['purelib'])")
	local dst_pyfile="$site_packages_path/sitecustomize.py"
	if [ ! -f "$dst_pyfile" ] || [ "$src_pyfile" -nt "$dst_pyfile" ]; then
		if cp -p "$src_pyfile" "$dst_pyfile"; then echo "Installed sitecustomize.py hook in $dst_pyfile"
		else echo -e "\e[31m=============== sitecustomize.py hook error: copy failed.\e[0m" >&2; exit 1; fi
	fi
	return 0
}

get_dri_gids() {
	local node; RENDER_GID=""; VIDEO_GID=""
	if [[ "${OSTYPE-}" == linux* ]]; then
		for node in /dev/dri/renderD*; do
			if [[ ! -c "$node" ]]; then continue; fi
			RENDER_GID="$(stat -c '%g' "$node" 2>/dev/null || true)"
			if [[ -n "$RENDER_GID" ]]; then break; fi
		done
		for node in /dev/dri/card*; do
			if [[ ! -c "$node" ]]; then continue; fi
			VIDEO_GID="$(stat -c '%g' "$node" 2>/dev/null || true)"
			if [[ -n "$VIDEO_GID" ]]; then break; fi
		done
	fi
	export RENDER_GID VIDEO_GID
	{
		if [[ -n "$RENDER_GID" ]]; then printf 'RENDER_GID=%s\n' "$RENDER_GID"; fi
		if [[ -n "$VIDEO_GID" ]]; then printf 'VIDEO_GID=%s\n' "$VIDEO_GID"; fi
	} > "$SCRIPT_DIR/.env"
	return 0
}

build_docker_image() {
	local ARG="$1"
	if [[ -z "$ARG" ]]; then echo "build_docker_image() error: ARG is empty" >&2; return 1; fi
	local cmd_options=""
	local py_vers
	py_vers="$(printf '%s' "$ARG" | $PY_CMD -c 'import json,sys; v=json.load(sys.stdin).get("pyvenv"); print(f"{v[0]}.{v[1]}" if v else "")' 2>/dev/null)"
	[[ -z "$py_vers" ]] && py_vers="$PYTHON_VERSION"
	ISO3_LANG="$(get_iso3_lang "${OS_LANG:-en}")"
	export PYTHON_VERSION="$py_vers"
	export DOCKER_DEVICE_STR="$ARG"
	export DOCKER_PROGRAMS_STR="${DOCKER_PROGRAMS[*]}"
	export CALIBRE_INSTALLER_URL
	export ISO3_LANG
	case "$DEVICE_TAG" in
		cpu) cmd_options="";; cu*) cmd_options="--gpus all";; rocm*) cmd_options="--device=/dev/kfd --device=/dev/dri";; jetson*) cmd_options="--runtime nvidia --gpus all";; xpu|vulkan) cmd_options="--device=/dev/dri";;
	esac
	local hsa_override=""
	if [[ "$DEVICE_TAG" == rocm* ]]; then
		# same resolution as the native probe (torch-free part of detect_gpu.py), run on the host where lspci and the card are visible
		hsa_override="$($PY_CMD -c 'import sys; sys.path.insert(0, sys.argv[1]); import detect_gpu; print(detect_gpu.handle_rocm_override() or "")' "$SCRIPT_DIR/components" 2>/dev/null)" || hsa_override=""
		if [[ -n "$hsa_override" ]]; then
			cmd_options+=" -e HSA_OVERRIDE_GFX_VERSION=$hsa_override"
		fi
	fi
	DOCKER_IMG_NAME="${DOCKER_IMG_NAME}:${DEVICE_TAG}"
	case "$DEVICE_TAG" in
		cpu|mps) COMPOSE_PROFILES=cpu;; cu*) COMPOSE_PROFILES=cuda;; rocm*) COMPOSE_PROFILES=rocm;; jetson*) COMPOSE_PROFILES=jetson;; xpu) COMPOSE_PROFILES=xpu;; vulkan) COMPOSE_PROFILES=vulkan;; *) COMPOSE_PROFILES=cpu;;
	esac
	# a vulkan image runs on the CPU too: without /dev/dri (no GPU, Docker Desktop on macOS) it is run like the cpu image
	if [[ "$DEVICE_TAG" == "vulkan" && ! -e /dev/dri ]]; then
		cmd_options=""
		COMPOSE_PROFILES=cpu
	fi
	export COMPOSE_PROFILES
	get_dri_gids
	SERVICE="ebook2audiobook-${COMPOSE_PROFILES}"
	if [[ "$DOCKER_MODE" == "podman" ]]; then
		if ! command -v podman >/dev/null 2>&1; then echo "ERROR: podman is not installed" >&2; return 1; fi
		if ! command -v podman-compose >/dev/null 2>&1 || ! podman-compose -f podman-compose.yml config >/dev/null 2>&1; then echo "WARNING: podman-compose is missing or podman-compose.yml is not valid" >&2; fi
		echo "--> Using podman build"
		podman build --network=host --no-cache -t "$DOCKER_IMG_NAME" -f Dockerfile --build-arg PYTHON_VERSION="$py_vers" --build-arg APP_VERSION="$APP_VERSION" --build-arg DEVICE_TAG="$DEVICE_TAG" --build-arg DOCKER_DEVICE_STR="$ARG" --build-arg DOCKER_PROGRAMS_STR="${DOCKER_PROGRAMS[*]}" --build-arg CALIBRE_INSTALLER_URL="$CALIBRE_INSTALLER_URL" --build-arg ISO3_LANG="$ISO3_LANG" . || return 1
		echo "Docker image ready! to run your docker: "
		echo "Podman Compose:"
		echo "	GUI mode: ${hsa_override:+HSA_OVERRIDE_GFX_VERSION=$hsa_override }DEVICE_TAG=$DEVICE_TAG podman-compose -f podman-compose.yml --profile $COMPOSE_PROFILES up"
		echo "	Headless mode: ${hsa_override:+HSA_OVERRIDE_GFX_VERSION=$hsa_override }DEVICE_TAG=$DEVICE_TAG podman-compose -f podman-compose.yml --profile $COMPOSE_PROFILES run --rm -v \"/mnt/c/Users/myname/whatever/custom_voice:/app/custom_voice\" $SERVICE --headless --ebook \"/app/ebooks/tests/test_eng.txt\" --tts_engine yourtts --language eng --voice \"/app/Desktop/myvoice.wav\" [etc.]"
	elif [[ "$DOCKER_MODE" == "compose" ]]; then
		if ! docker compose config --services 2>/dev/null | grep -q .; then echo "ERROR: docker compose found no services or yml file is not valid." >&2; return 1; fi
		echo "--> Using docker compose"
		BUILD_NAME="$DOCKER_IMG_NAME" docker compose -f docker-compose.yml build --no-cache --build-arg PYTHON_VERSION="$py_vers" --build-arg APP_VERSION="$APP_VERSION" --build-arg DEVICE_TAG="$DEVICE_TAG" --build-arg DOCKER_DEVICE_STR="$ARG" --build-arg DOCKER_PROGRAMS_STR="${DOCKER_PROGRAMS[*]}" --build-arg CALIBRE_INSTALLER_URL="$CALIBRE_INSTALLER_URL" --build-arg ISO3_LANG="$ISO3_LANG" || return 1
		echo "Docker image ready! to run your docker: "
		echo "Docker Compose:"
		echo "	GUI mode: ${hsa_override:+HSA_OVERRIDE_GFX_VERSION=$hsa_override }DEVICE_TAG=$DEVICE_TAG docker compose --profile $COMPOSE_PROFILES up --no-log-prefix"
		echo "	Headless mode: ${hsa_override:+HSA_OVERRIDE_GFX_VERSION=$hsa_override }DEVICE_TAG=$DEVICE_TAG docker compose --profile $COMPOSE_PROFILES run --rm -v \"/mnt/c/Users/myname/whatever/custom_voice:/app/custom_voice\" $SERVICE --headless --ebook \"/app/ebooks/tests/test_eng.txt\" --tts_engine yourtts --language eng --voice \"/app/Desktop/myvoice.wav\" [etc.]"
	else
		echo "--> Using docker build"
		docker build --no-cache --progress plain --build-arg PYTHON_VERSION="$py_vers" --build-arg APP_VERSION="$APP_VERSION" --build-arg DEVICE_TAG="$DEVICE_TAG" --build-arg DOCKER_DEVICE_STR="$ARG" --build-arg DOCKER_PROGRAMS_STR="${DOCKER_PROGRAMS[*]}" --build-arg CALIBRE_INSTALLER_URL="$CALIBRE_INSTALLER_URL" --build-arg ISO3_LANG="$ISO3_LANG" -t "$DOCKER_IMG_NAME" . || return 1
		docker image prune --force
		echo "Docker image ready! to run your docker: "
		echo "	GUI mode: docker run --security-opt label=disable -v \"./ebooks:/app/ebooks\" -v \"./audiobooks:/app/audiobooks\" -v \"./models:/app/models\" -v \"./voices:/app/voices\" -v \"./tmp:/app/tmp\" -v \"e2a_venvs:/app/lib/classes/tts_engines/venvs\" ${cmd_options} --rm -it -p 7860:7860 $DOCKER_IMG_NAME"
		echo "	Headless mode: docker run --security-opt label=disable -v \"./ebooks:/app/ebooks\" -v \"./audiobooks:/app/audiobooks\" -v \"./models:/app/models\" -v \"./voices:/app/voices\" -v \"./tmp:/app/tmp\" -v \"e2a_venvs:/app/lib/classes/tts_engines/venvs\" -v \"/my/real/ebooks/folder/absolute/path:/app/custom_ebooks\" -v \"/my/real/output/folder/absolute/path:/app/audiobooks\" ${cmd_options} --rm -it -p 7860:7860 $DOCKER_IMG_NAME --headless --ebook /app/custom_ebooks/myfile.pdf [--voice /app/my/voicepath/voice.mp3 etc..]"
	fi
}

######################################## END of functions

if [[ "$SCRIPT_MODE" == "$NATIVE" ]]; then
	chmod 777 "$TMPDIR"
	if [[ -n "${VIRTUAL_ENV:-}" && "$VIRTUAL_ENV" != "$SCRIPT_DIR/$PYTHON_ENV" ]]; then CURRENT_PYVENV="$VIRTUAL_ENV"; fi
	if [[ -n "$CURRENT_PYVENV" ]]; then
		echo -e "\e[31m=============== Error: Current python virtual environment detected: $CURRENT_PYVENV.\e[0m"
		echo -e "This script runs with its own virtual env and must be out of any other virtual environment when it's launched."
		echo -e "Run 'deactivate' and retry."
		exit 1
	fi
fi

if [[ "$SCRIPT_MODE" == "$NATIVE" ]]; then check_path_length || exit 1; fi
check_python || exit 1

# Validate command arguments against conf.py
if [ ${#ARGS[@]} -gt 0 ]; then
	VALID_ARGS=$("$PY_CMD" -c 'from lib.conf import cli_options; print(" ".join(cli_options))')
	for arg in "${ARGS[@]}"; do
		if [ "${arg:0:2}" = "--" ]; then
			if ! echo " $VALID_ARGS " | grep -q " $arg "; then
				echo "ERROR: Unknown option \"$arg\""
				exit 1
			fi
		fi
	done
fi

if [[ -n "${arguments[help]+exists}" && ${arguments[help]} == true ]]; then
	"$PY_CMD" -u "$SCRIPT_DIR/app.py" "${ARGS[@]}"
else
	if [[ "$SCRIPT_MODE" != "$FULL_DOCKER" ]]; then check_uv || exit 1; fi
	if [[ "$SCRIPT_MODE" == "$BUILD_DOCKER" ]]; then
		if [[ "$DOCKER_DEVICE_STR" == "" ]]; then
			check_docker || exit 1
			DEVICE_INFO_STR="$(check_device_info "${SCRIPT_MODE}")"
			if [[ "$DEVICE_INFO_STR" == "" ]]; then echo "check_device_info() error: result is empty"; exit 1; fi
			if [[ "$DEVICE_TAG" == "" ]]; then DEVICE_TAG=$(json_get "tag"); fi
			if [[ "$PODMAN_DESKTOP" == "1" ]]; then
				if podman image exists "localhost/${DOCKER_IMG_NAME}:${DEVICE_TAG}" >/dev/null 2>&1; then
					echo "[STOP] Podman image 'localhost/${DOCKER_IMG_NAME}:${DEVICE_TAG}' already exists. Aborting build."
					echo "Delete it using: podman rmi -f localhost/${DOCKER_IMG_NAME}:${DEVICE_TAG}"
					exit 1
				fi
			elif [[ "$DOCKER_DESKTOP" == "1" ]]; then
				if docker image inspect "${DOCKER_IMG_NAME}:${DEVICE_TAG}" >/dev/null 2>&1; then
					echo "[STOP] Docker image '${DOCKER_IMG_NAME}:${DEVICE_TAG}' already exists. Aborting build."
					echo "Delete it using: docker rmi ${DOCKER_IMG_NAME}:${DEVICE_TAG} --force"
					exit 1
				fi
			fi
			build_docker_image "$DEVICE_INFO_STR" || exit 1
		else
			if ! $PY_CMD - "$DOCKER_DEVICE_STR" <<'EOF'
import json
import sys
json.loads(sys.argv[1])
EOF
			then echo "Invalid DOCKER_DEVICE_STR: expected valid JSON"; exit 1; fi
			printf '%s' "$DOCKER_DEVICE_STR" > .device_info.json
			install_device_packages "$DOCKER_DEVICE_STR" || exit 1
			install_python_packages || exit 1
			check_sitecustomized || exit 1
		fi
	elif [[ "$SCRIPT_MODE" == "$NATIVE" ]]; then
		######## ROCm: torch needs rw on /dev/kfd + /dev/dri/renderD* (group render or video, distro dependent)
		if [[ "${OSTYPE-}" == linux* && -c /dev/kfd && -f "$SCRIPT_DIR/.device_info.json" ]] && [[ "$("$PY_CMD" -c 'import json,sys; print(json.load(open(sys.argv[1])).get("name") or "")' "$SCRIPT_DIR/.device_info.json" 2>/dev/null || true)" == "rocm" ]]; then
			ROCM_USER="${USER:-$(id -un)}"
			ROCM_GROUPS=()
			ROCM_GROUPS_MISSING=()
			for node in /dev/kfd /dev/dri/renderD*; do
				if [[ ! -c "$node" ]] || [[ -r "$node" && -w "$node" ]]; then continue; fi
				grp="$(stat -c '%G' "$node" 2>/dev/null || true)"
				if [[ -z "$grp" || "$grp" == "root" || " ${ROCM_GROUPS[*]-} " == *" $grp "* ]]; then continue; fi
				ROCM_GROUPS+=("$grp")
				if ! id -nG "$ROCM_USER" 2>/dev/null | tr ' ' '\n' | grep -qx "$grp"; then ROCM_GROUPS_MISSING+=("$grp"); fi
			done
			if (( ${#ROCM_GROUPS[@]} > 0 )); then
				ROCM_OK="1"
				if [[ -n "${E2A_ROCM_REEXEC-}" ]] || ! command -v sg &>/dev/null; then ROCM_OK="0"
				elif (( ${#ROCM_GROUPS_MISSING[@]} > 0 )); then
					if [[ -t 0 ]] || sudo -n true 2>/dev/null; then
						echo "Adding $ROCM_USER to group(s) ${ROCM_GROUPS_MISSING[*]} for ROCm GPU access (requires sudo)…"
						for grp in "${ROCM_GROUPS_MISSING[@]}"; do sudo gpasswd -a "$ROCM_USER" "$grp" >/dev/null || ROCM_OK="0"; done
					else ROCM_OK="0"; fi
				fi
				if [[ "$ROCM_OK" == "1" ]]; then
					# the login session keeps its old groups: re-exec through sg, innermost sg restores the current primary group
					ROCM_CMD="$(printf '%q ' "$BASH" "$SCRIPT_DIR/$(basename "$script_path")" "${ARGS[@]}")"
					for grp in "$(id -gn)" "${ROCM_GROUPS[@]}"; do ROCM_CMD="sg $(printf '%q' "$grp") -c $(printf '%q' "exec $ROCM_CMD")"; done
					export E2A_ROCM_REEXEC="1"
					eval "exec $ROCM_CMD"
				fi
				echo -e "\e[33m=============== No read/write access to the ROCm GPU, torch will fall back to CPU. Add $ROCM_USER to: ${ROCM_GROUPS[*]} (sudo gpasswd -a $ROCM_USER <group>) then log out and back in.\e[0m"
			fi
		fi
		check_sitecustomized || exit 1
		check_desktop_app || exit 1
		uv run --no-project -- "$PY_CMD" -u "$SCRIPT_DIR/app.py" --script_mode "$SCRIPT_MODE" "${ARGS[@]}" || exit 1
	elif [[ "$SCRIPT_MODE" == "$FULL_DOCKER" ]]; then
		check_sitecustomized || exit 1
		"$PY_CMD" -u "$SCRIPT_DIR/app.py" --script_mode "$SCRIPT_MODE" "${ARGS[@]}" || exit 1
	else
		echo -e "\e[31m=============== ebook2audiobook is not correctly installed.\e[0m"
	fi
fi
exit 0