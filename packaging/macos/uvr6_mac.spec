# -*- mode: python ; coding: utf-8 -*-
"""PyInstaller spec for the UVR6 macOS app (Apple Silicon, arm64 native).

Build from the repository root:

    pyinstaller packaging/macos/uvr6_mac.spec --noconfirm

The result is dist/UVR6.app. One of the flavour installs (requirements/base.txt
plus requirements/macos.txt) must already be in the venv that runs PyInstaller.

Notes:
* resources are collected into uvr6/... because uvr6.paths resolves them from
  the package directory (sys._MEIPASS/uvr6/... inside the bundle),
* the signalsmith_stretch binary is bundled at the root when it is built
  (tools/signalsmith/build_unix.sh), where uvr6.platform._candidate_dirs looks,
* uvr6.archs modules are loaded by name at run time (uvr6.inference.variants),
  so collect_submodules('uvr6') pulls the whole package in.
"""
from pathlib import Path

from PyInstaller.utils.hooks import collect_submodules, collect_dynamic_libs

ROOT = Path(SPECPATH).parent.parent

datas = [
    (str(ROOT / "uvr6" / "ui" / "resources"), "uvr6/ui/resources"),
    (str(ROOT / "uvr6" / "ui" / "translations"), "uvr6/ui/translations"),
    (str(ROOT / "uvr6" / "data"), "uvr6/data"),
    (str(ROOT / "uvr6" / "archs" / "vr_network" / "modelparams"),
     "uvr6/archs/vr_network/modelparams"),
]
signalsmith = ROOT / "signalsmith_stretch"
if signalsmith.is_file():
    datas.append((str(signalsmith), "."))

hiddenimports = collect_submodules("uvr6") + [
    "uvr6.models.installer",   # imported by name in uvr6.ui.main_window
    "demucs",                  # Demucs checkpoints name the module
    "torchvision",             # onnx2pytorch imports it; its compiled
                               # operators (_C_stable.so, the nms kernel)
                               # must ship, otherwise frozen MDX-Net
    "torchvision.transforms",  # fails at import: nms does not exist
]

# torchvision's compiled operators live in extension libraries that the
# automatic dependency scan misses (they are dlopen'ed by path via
# _get_extension_path, not imported), so collect them explicitly. The
# destination must be the torchvision package dir where the loader looks.
import torchvision as _torchvision

_tv_dir = Path(_torchvision.__file__).parent
tv_binaries = collect_dynamic_libs("torchvision") + [
    (str(_tv_dir / name), "torchvision")
    for name in ("_C_stable.so", "image_stable.so")
    if (_tv_dir / name).is_file()
]

a = Analysis(
    [str(ROOT / "packaging" / "macos" / "uvr6_mac.py")],
    pathex=[str(ROOT)],
    datas=datas,
    binaries=tv_binaries,
    hiddenimports=hiddenimports,
    excludes=[
        "tkinter",
        "torch_directml",
        "onnxruntime_directml",
        "diffq",               # quantized Demucs v1/v2 only; no Windows-free wheels, not installed
    ],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="UVR6",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,             # a windowed app: no Terminal on launch
    disable_windowed_traceback=False,
    codesign_identity=None,    # ad-hoc signed by the toolchain; notarization is out of scope
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    name="UVR6",
)

app = BUNDLE(
    coll,
    name="UVR6.app",
    icon=str(ROOT / "packaging" / "macos" / "UVR6.icns"),
    bundle_identifier="com.ultimatevocalremover.uvr6",
    info_plist={
        "CFBundleName": "UVR6",
        "CFBundleDisplayName": "Ultimate Vocal Remover 6",
        "CFBundleShortVersionString": "6.0.0",
        "NSHighResolutionCapable": True,
        "LSApplicationCategoryType": "public.app-category.music",
        "NSHumanReadableCopyright": "MIT License — Ultimate Vocal Remover contributors",
    },
)
