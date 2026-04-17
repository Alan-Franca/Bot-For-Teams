# -*- mode: python ; coding: utf-8 -*-
# TeamsAutomator.spec — single-file build for distribution.
# Run with: pyinstaller TeamsAutomator.spec

import sys
from PyInstaller.utils.hooks import collect_data_files, collect_submodules

# Collect all customtkinter assets (themes, images, fonts)
ctk_datas = collect_data_files('customtkinter')

a = Analysis(
    ['main.py'],
    pathex=['.'],
    binaries=[],
    datas=ctk_datas,          # Only customtkinter assets — NO secret.key
    hiddenimports=[
        # pywinauto
        'pywinauto',
        'pywinauto.application',
        'pywinauto.keyboard',
        'pywinauto.win32_hooks',
        'pywinauto.base_wrapper',
        'pywinauto.controls',
        'pywinauto.controls.uia_controls',
        'pywinauto.controls.hwnd_controls',
        'pywinauto.controls.common_controls',
        'pywinauto.uia_element_info',
        'pywinauto.win32_element_info',
        # COM / Windows
        'pythoncom',
        'pywintypes',
        'win32api',
        'win32con',
        'win32gui',
        'win32process',
        # Database
        'peewee',
        # UI
        'customtkinter',
        'packaging.version',
        'packaging.specifiers',
        'packaging.requirements',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)

# --onefile: merge everything into a single executable
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='TeamsAutomator',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,           # No console window (GUI only)
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    # Optionally add an icon: icon='path/to/icon.ico'
)
