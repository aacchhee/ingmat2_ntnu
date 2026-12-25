"""Check the two Basic python tabs on a phone with Playwright and Chromium.

Build imag2022, serve site/ and run
python tests/check-tab-widths.py http://localhost:8000/imag2022
For offline checks MATHJAX_DIR can point to the unpacked mathjax@3.2.2 package.
"""
import os
from pathlib import Path
import sys

from playwright.sync_api import sync_playwright


def check(browser, course):
    page = browser.new_page(viewport={"width": 375, "height": 812}, service_workers="block")
    if root := os.getenv("MATHJAX_DIR"):
        cdn = "https://cdn.jsdelivr.net/npm/mathjax@3.2.2/"
        page.route(cdn + "**", lambda route: route.fulfill(
            path=Path(root) / route.request.url.removeprefix(cdn),
            headers={"Access-Control-Allow-Origin": "*"},
        ))

    errors = []
    for chapter in ("pde-06-string", "fourier-02-modes"):
        page.goto(f"{course}/pages/{chapter}.html#basicpython")
        pane = page.locator("main .tab-pane.active:has(> #basicpython)")
        pane.wait_for()
        pane.locator("details").evaluate_all("items => items.forEach(item => item.open = true)")
        # A missing typesetter would leave the long formula as wrappable text.
        page.evaluate("MathJax.startup.promise")
        page.evaluate("document.fonts.ready")
        width = page.evaluate("document.documentElement.scrollWidth")
        if width > page.viewport_size["width"]:
            errors.append(f"{chapter} #basicpython: {width} px ved 375 px")
    if errors:
        sys.exit("\n".join(errors))
    print("Begge fanene får plass ved 375 px.")


if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.getenv("CHROMIUM_EXECUTABLE"))
        check(browser, sys.argv[1].rstrip("/"))
        browser.close()
