# -*- mode: python ; coding: utf-8 -*-

import os
import sys

extra_binaries = []

candidate_prefixes = []
for prefix in (
    os.environ.get("CONDA_PREFIX"),
    sys.base_prefix,
    sys.prefix,
    os.path.dirname(getattr(sys, "_base_executable", "") or ""),
):
    if prefix and prefix not in candidate_prefixes:
        candidate_prefixes.append(prefix)

dll_search_dirs = []
for prefix in candidate_prefixes:
    for subdir in ("Library\\bin", "DLLs", ""):
        dll_dir = os.path.join(prefix, subdir) if subdir else prefix
        if os.path.isdir(dll_dir) and dll_dir not in dll_search_dirs:
            dll_search_dirs.append(dll_dir)

required_dlls = (
    "ffi.dll",
    "libffi-8.dll",
    "libbz2.dll",
    "bz2.dll",
    "liblzma.dll",
    "lzma.dll",
    "libexpat.dll",
)
seen_binary_paths = set()
for dll_name in required_dlls:
    for dll_dir in dll_search_dirs:
        dll_path = os.path.join(dll_dir, dll_name)
        if os.path.exists(dll_path):
            normalized_path = os.path.normcase(os.path.normpath(dll_path))
            if normalized_path not in seen_binary_paths:
                extra_binaries.append((dll_path, "."))
                seen_binary_paths.add(normalized_path)
            break

a = Analysis(
    ['parcel_main.py'],
    pathex=[],
    binaries=extra_binaries,
    datas=[
        ('map.html', '.'),
        ('map_tiles/no_tile_found.png', 'map_tiles'),
        ('web_resources', 'web_resources'),
        ('translated_es.qm', '.'),
        ('DRONETOOLS.ico', '.'),
        ('Plot_Planner_Splash.png', '.')
    ],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=1,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='Plot Planner',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon="C:\\Users\\PC1\\Developer\\Parcel-Planner\\Parcel-Planner\\DRONETOOLS.ico",
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name='Plot Planner',
)
