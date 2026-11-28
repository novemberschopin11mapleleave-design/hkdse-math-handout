#!/usr/bin/env python3
"""Render a local HTML file to PDF using headless Chrome/Chromium."""
from __future__ import annotations
import argparse, os, shutil, subprocess, sys, tempfile
from pathlib import Path

def find_chrome(explicit: str | None = None) -> str:
    if explicit:
        return explicit
    env = os.environ.get("CHROME_PATH")
    if env:
        return env
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        str(Path(os.environ.get("LOCALAPPDATA", "")) / "Google/Chrome/Application/chrome.exe"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/usr/bin/google-chrome",
        "/usr/bin/chromium",
        "/usr/bin/chromium-browser",
    ]
    for c in candidates:
        if c and Path(c).exists():
            return c
    for name in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        p = shutil.which(name)
        if p:
            return p
    raise SystemExit("Chrome/Chromium not found. Pass --chrome <path> or set CHROME_PATH.")

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("pdf")
    ap.add_argument("--chrome")
    args = ap.parse_args()
    html = Path(args.html).resolve()
    pdf = Path(args.pdf).resolve()
    if not html.exists():
        raise SystemExit(f"HTML not found: {html}")
    pdf.parent.mkdir(parents=True, exist_ok=True)
    chrome = find_chrome(args.chrome)
    with tempfile.TemporaryDirectory(prefix="handout-chrome-") as tmp:
        cmd = [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            f"--user-data-dir={tmp}",
            f"--print-to-pdf={pdf}",
            html.as_uri(),
        ]
        proc = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if proc.returncode != 0 or not pdf.exists():
            sys.stderr.write(proc.stderr[-1500:])
            raise SystemExit(f"PDF render failed (exit {proc.returncode})")
    print(f"PDF written: {pdf} ({pdf.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
