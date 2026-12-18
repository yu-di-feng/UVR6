#!/bin/sh
# Build UVR6.app for Apple Silicon from source.
#
# Prerequisites:
#   * the venv has requirements/base.txt and requirements/macos.txt installed
#   * pyinstaller is installed in the same venv
#
# Usage:  sh packaging/macos/build_macos_app.sh
set -e
cd "$(dirname "$0")/../.."

# the app icon: rebuild the .icns from the bundled PNG when it is missing
if [ ! -f packaging/macos/UVR6.icns ]; then
    ICONSET="$(mktemp -d)/UVR6.iconset"
    mkdir -p "$ICONSET"
    SRC=uvr6/ui/resources/img/uvr6_icon.png
    for s in 16 32 64 128 256 512 1024; do
        sips -z "$s" "$s" "$SRC" --out "$ICONSET/icon_${s}x${s}.png" >/dev/null
        [ "$s" -le 512 ] && sips -z "$((s*2))" "$((s*2))" "$SRC" \
            --out "$ICONSET/icon_${s}x${s}@2x.png" >/dev/null
    done
    iconutil -c icns "$ICONSET" -o packaging/macos/UVR6.icns
fi

# the Signalsmith time-stretch engine, built once (Rubber Band stays the fallback)
if [ ! -f signalsmith_stretch ]; then
    sh tools/signalsmith/build_unix.sh
fi

# the Python that runs PyInstaller: the repo's own .venv or the parent folder's
if [ -x .venv/bin/python ]; then
    PY=.venv/bin/python
elif [ -x ../.venv/bin/python ]; then
    PY=../.venv/bin/python
else
    echo "error: no .venv found (install requirements/base.txt and requirements/macos.txt first)" >&2
    exit 1
fi

"$PY" -m PyInstaller packaging/macos/uvr6_mac.spec --noconfirm
echo "Built dist/UVR6.app"
