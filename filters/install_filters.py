#!/usr/bin/env python3
"""Install Russian filter lists into the default Ladybird profile."""
import os
import sys
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "ladybird-filter-lists"))
try:
    from ladybird_filter_lists.paths import profile_lists_dir, KNOWN
except Exception:
    KNOWN = {}
    def profile_lists_dir(profile="default"):
        import platform
        if platform.system() == "Darwin":
            root = os.path.expanduser("~/Library/Application Support/Ladybird")
        elif platform.system() == "Linux":
            root = os.path.expanduser("~/.local/share/Ladybird")
        else:
            root = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Ladybird")
        return os.path.join(root, "Profiles", profile, "ContentBlocking", "Lists")

RU_LISTS = {
    "ruadlist": "https://easylist-downloads.adblockplus.org/ruadlist+easylist.txt",
    "adguard-russian": "https://filters.adtidy.org/extension/ublock/filters/1.txt",
    "adguard-base": "https://filters.adtidy.org/extension/ublock/filters/2.txt",
    "adguard-tracking": "https://filters.adtidy.org/extension/ublock/filters/3.txt",
    "adguard-annoyance": "https://filters.adtidy.org/extension/ublock/filters/14.txt",
}

def main():
    d = profile_lists_dir("default")
    os.makedirs(d, exist_ok=True)
    for name, url in RU_LISTS.items():
        out = os.path.join(d, name)
        print(f"Downloading {name}...")
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "ladybird-russian-addon/0.1"})
            with urllib.request.urlopen(req) as resp, open(out, "wb") as f:
                f.write(resp.read())
            print(f"  -> {out} ({os.path.getsize(out)} bytes)")
        except Exception as e:
            print(f"  failed: {e}")

if __name__ == "__main__":
    main()
EOF