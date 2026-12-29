"""Check selected tabs on a phone with Playwright and Chromium.

Build imag2022 and imag2024, serve site/ and run
python tests/check-tab-widths.py http://localhost:8000/imag2022
python tests/check-tab-widths.py http://localhost:8000/imag2024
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
    tabs = [("pde-06-string", "basicpython"), ("fourier-02-modes", "basicpython")]
    if course.endswith("/imag2024"):
        tabs = [
            ("felles-01-surfaces", "measured-surface"),
            ("felles-02-partials", "measured-gradient"),
            ("felles-02-partials", "different-units"),
            ("felles-03-extrema", "three-heights"),
            ("felles-03-extrema", "saddle-slices"),
            ("felles-03-extrema", "plate-diagonal"),
            ("felles-03-extrema", "survey-edge"),
            ("felles-04-taylor", "prediction-errors"),
        ]
    for chapter, tab in tabs:
        page.goto(f"{course}/pages/{chapter}.html#{tab}")
        pane = page.locator(f"main .tab-pane.active:has(#{tab})")
        pane.wait_for()
        pane.locator("details").evaluate_all("items => items.forEach(item => item.open = true)")
        # A missing typesetter would leave the long formula as wrappable text.
        page.evaluate("MathJax.startup.promise")
        page.evaluate("document.fonts.ready")
        width = page.evaluate("document.documentElement.scrollWidth")
        if width > page.viewport_size["width"]:
            errors.append(f"{chapter} #{tab}: {width} px ved 375 px")
        # A page can fit while a measurement wraps in the middle of a number.
        if tab != "basicpython":
            split = pane.locator("td").evaluate_all(r"""cells => cells.filter(cell => {
                if (!/^\d+,\d+$/.test(cell.textContent.trim())) return false;
                const range = document.createRange();
                range.selectNodeContents(cell);
                return range.getBoundingClientRect().height > parseFloat(getComputedStyle(cell).lineHeight);
            }).map(cell => cell.textContent)""")
            if split:
                errors.append(f"{chapter} #{tab}: linjeskift i {split}")
    if errors:
        sys.exit("\n".join(errors))
    print(f"{len(tabs)} faner får plass ved 375 px.")


if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.getenv("CHROMIUM_EXECUTABLE"))
        check(browser, sys.argv[1].rstrip("/"))
        browser.close()
