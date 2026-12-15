#!/usr/bin/env python3
"""Fail the CI build if the Intel app bundle is incomplete or has wrong architecture."""
from pathlib import Path
import plistlib
import subprocess
import sys

app = Path("build/Build/Products/Release/MusicLifeMac.app")
plist_path = app / "Contents/Info.plist"
exe_path = app / "Contents/MacOS/MusicLifeMac"

for path in (plist_path, exe_path):
    if not path.is_file():
        sys.exit(f"Missing required app bundle file: {path}")

with plist_path.open("rb") as stream:
    info = plistlib.load(stream)

if info.get("CFBundleExecutable") != "MusicLifeMac":
    sys.exit("Unexpected CFBundleExecutable in Info.plist")
if not info.get("CFBundleIdentifier"):
    sys.exit("CFBundleIdentifier is missing")
if not info.get("CFBundlePackageType") == "APPL":
    sys.exit("Bundle is not marked as an application")

archs = subprocess.check_output(["lipo", "-archs", str(exe_path)], text=True).strip().split()
if "x86_64" not in archs:
    sys.exit(f"Intel x86_64 slice missing; found: {archs}")

if not exe_path.stat().st_mode & 0o111:
    sys.exit("App executable does not have execute permission")

print(f"Verified {app}: bundle metadata OK; architectures: {' '.join(archs)}")
