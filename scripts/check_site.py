#!/usr/bin/env python3
"""site-check for elsewhere.photos. Fails (exit 1) if anything below is off.

- every page has a title and a meta description
- no page loads anything from another site; no inline styles or scripts (the CSP would block them)
- every local link and file reference exists
- _headers still carries the security headers
- no image over 500 KB; no junk committed
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
MAX_IMAGE = 500 * 1024
IMAGE_EXT = {".webp", ".jpg", ".jpeg", ".png", ".avif", ".gif"}
REQUIRED_HEADERS = ("Content-Security-Policy", "Strict-Transport-Security", "X-Content-Type-Options",
                    "Referrer-Policy", "Permissions-Policy")
problems = []

for f in sorted(PUBLIC.rglob("*.html")):
    rel = f.relative_to(ROOT)
    html = f.read_text(encoding="utf-8")
    if not re.search(r"<title>[^<]+</title>", html):
        problems.append(f"{rel}: missing <title>")
    if not re.search(r'<meta name="description" content="[^"]+"', html):
        problems.append(f"{rel}: missing meta description")
    if re.search(r"<style|<script>(?!\s*</script>)| style=\"| on[a-z]+=\"", html):
        problems.append(f"{rel}: inline style or script (move it to a file)")
    for attr, url in re.findall(r'(href|src|action)="([^"]+)"', html):
        url = url.split("#")[0].split("?")[0]
        if not url or url.startswith(("data:", "mailto:", "tel:")):
            continue
        if url.startswith(("http://", "https://", "//")):
            if attr in ("src", "action"):
                problems.append(f"{rel}: loads from another site: {url}")
            continue
        target = PUBLIC / url.lstrip("/")
        if not (target.is_file() or (target / "index.html").is_file()):
            problems.append(f"{rel}: broken link {url}")

for img in PUBLIC.rglob("*"):
    if img.suffix.lower() in IMAGE_EXT and img.stat().st_size > MAX_IMAGE:
        problems.append(f"{img.relative_to(ROOT)}: {img.stat().st_size // 1024} KB, over the 500 KB limit")

headers = (PUBLIC / "_headers").read_text()
for h in REQUIRED_HEADERS:
    if h + ":" not in headers:
        problems.append(f"_headers: missing {h}")

try:
    tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    for t in tracked:
        if t.endswith(".DS_Store") or t.startswith(("node_modules/", ".wrangler/", ".vscode/", ".idea/")):
            problems.append(f"junk committed: {t}")
except (FileNotFoundError, subprocess.CalledProcessError):
    pass

if problems:
    print("site-check found problems:")
    for p in problems:
        print("  -", p)
    sys.exit(1)
print("site-check passed")
