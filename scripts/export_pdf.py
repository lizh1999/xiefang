#!/usr/bin/env python3
"""将 resume.html 导出为 resume.pdf（A4 无边距，保留背景色）"""

from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
HTML_PATH = ROOT / "resume.html"
PDF_PATH = ROOT / "resume.pdf"


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(HTML_PATH.as_uri())
        page.pdf(
            path=str(PDF_PATH),
            format="A4",
            print_background=True,
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
        )
        browser.close()

    print(f"PDF saved: {PDF_PATH}")


if __name__ == "__main__":
    main()
