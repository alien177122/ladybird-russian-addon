#!/usr/bin/env python3
"""Installer for Ladybird Russian Addon."""
import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
import tarfile
import urllib.request

ROOT = os.path.expanduser("~/.ladybird-russian-addon")
SRC = os.path.join(ROOT, "src")
PATCHES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "patches")
TRANSLATIONS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "translations")
FILTERS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "filters")

RELEASES_URL = "https://download.ladybird.org/releases.json"


def fetch_latest_version():
    with urllib.request.urlopen(RELEASES_URL) as r:
        return json.load(r)["releases"][0]["version"]


def download_source(version):
    os.makedirs(ROOT, exist_ok=True)
    url = f"https://download.ladybird.org/linux/{version}/ladybird-{version}-source.tar.xz"
    tarball = os.path.join(ROOT, f"ladybird-{version}-source.tar.xz")
    if not os.path.exists(tarball):
        print(f"Downloading {url}")
        urllib.request.urlretrieve(url, tarball)
    if os.path.exists(SRC):
        shutil.rmtree(SRC)
    os.makedirs(SRC, exist_ok=True)
    print("Extracting source")
    with tarfile.open(tarball, "r:xz") as t:
        t.extractall(SRC)
    # find extracted dir
    entries = os.listdir(SRC)
    if len(entries) == 1 and os.path.isdir(os.path.join(SRC, entries[0])):
        inner = os.path.join(SRC, entries[0])
        for item in os.listdir(inner):
            shutil.move(os.path.join(inner, item), os.path.join(SRC, item))
        os.rmdir(inner)
    print(f"Source ready in {SRC}")


def apply_patches():
    patches = sorted(f for f in os.listdir(PATCHES) if f.endswith(".patch"))
    if not patches:
        print("No patches to apply.")
        return
    for patch in patches:
        p = os.path.join(PATCHES, patch)
        print(f"Applying {patch}")
        subprocess.run(["git", "-C", SRC, "apply", p], check=True)


def copy_translations():
    dest = os.path.join(SRC, "UI", "translations")
    os.makedirs(dest, exist_ok=True)
    for f in os.listdir(TRANSLATIONS):
        if f.endswith((".ts", ".qm")):
            shutil.copy2(os.path.join(TRANSLATIONS, f), os.path.join(dest, f))
    print("Translations copied.")


def build():
    print("Building Ladybird (this may take a while)...")
    subprocess.run(["python3", os.path.join(SRC, "Meta", "ladybird.py"), "build"], cwd=SRC, check=True)


def install_macos():
    app_src = os.path.join(SRC, "Build", "release", "Ladybird.app")
    if not os.path.exists(app_src):
        # try alternate
        for root, _, files in os.walk(SRC):
            if "Ladybird.app" in files or os.path.isdir(os.path.join(root, "Ladybird.app")):
                app_src = os.path.join(root, "Ladybird.app")
                break
    dest = "/Applications/Ladybird.app"
    if os.path.exists(dest):
        shutil.rmtree(dest)
    shutil.copytree(app_src, dest)
    print(f"Installed to {dest}")


def install_linux():
    # find binary
    binary = None
    for root, _, files in os.walk(SRC):
        if "ladybird" in files and os.access(os.path.join(root, "ladybird"), os.X_OK):
            binary = os.path.join(root, "ladybird")
            break
    if not binary:
        print("Ladybird binary not found after build", file=sys.stderr)
        sys.exit(1)
    dest = "/usr/local/bin/ladybird"
    shutil.copy2(binary, dest)
    os.chmod(dest, 0o755)
    print(f"Installed to {dest}")


def install_filters():
    script = os.path.join(FILTERS, "install_filters.py")
    if os.path.exists(script):
        subprocess.run([sys.executable, script], check=False)


def main():
    parser = argparse.ArgumentParser(description="Ladybird Russian Addon installer")
    parser.add_argument("--version", help="Ladybird version (default: latest)")
    parser.add_argument("--source", help="Path to existing Ladybird source clone")
    parser.add_argument("--skip-build", action="store_true", help="Apply patches only, don't build")
    parser.add_argument("--skip-install", action="store_true", help="Build only, don't install")
    args = parser.parse_args()

    version = args.version or fetch_latest_version()
    print(f"Target Ladybird version: {version}")

    if args.source:
        global SRC
        SRC = args.source
        if not os.path.isdir(SRC):
            print(f"Source not found: {SRC}", file=sys.stderr)
            sys.exit(1)
    else:
        download_source(version)

    apply_patches()
    copy_translations()

    if args.skip_build:
        print("Skipping build (--skip-build).")
        return

    build()

    if args.skip_install:
        print("Skipping install (--skip-install).")
        return

    system = platform.system()
    if system == "Darwin":
        install_macos()
    elif system == "Linux":
        install_linux()
    else:
        print(f"Unsupported OS: {system}", file=sys.stderr)
        sys.exit(1)

    install_filters()
    print("Done! Ladybird Russian Addon installed.")


if __name__ == "__main__":
    main()
EOF