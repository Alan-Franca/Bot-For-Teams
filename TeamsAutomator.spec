# -*- mode: python ; coding: utf-8 -*-

from PyInstaller.utils.hooks import collect_data_files

ctk_datas = collect_data_files('customtkinter')

a = Analysis(
    ['main.py'],
    pathex=['.'],
    binaries=[],
    datas=ctk_datas,
    hiddenimports=[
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
        'pythoncom',
        'pywintypes',
        'win32api',
        'win32con',
        'win32gui',
        'win32process',
        'peewee',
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
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
