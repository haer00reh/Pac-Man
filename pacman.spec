from PyInstaller.utils.hooks import collect_all

pygame_datas, pygame_binaries, pygame_hiddenimports = collect_all("pygame")

a = Analysis(
    ["pac-man.py"],
    pathex=["."],
    binaries=pygame_binaries,
    datas=[
        ("assets", "assets"),
    ] + pygame_datas,
    hiddenimports=pygame_hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="PacMan",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    name="PacMan",
)
