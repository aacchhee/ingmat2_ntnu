"""After building and serving imag2022, run with Playwright and Chromium.

python tests/check-figure-print.py http://localhost:8000/imag2022
"""
import os
import sys

from playwright.sync_api import sync_playwright


def check(browser, course):
    page = browser.new_page(viewport={"width": 1200, "height": 900}, service_workers="block")
    errors = []
    for chapter, tab, scene in [
        ("01-surfaces", "plotting", "level"),
        ("02-partials", "slope", "slope"),
    ]:
        page.goto(f"{course}/pages/felles-{chapter}.html#{tab}")
        figure = page.locator(f"[data-felles3d={scene}]")
        board = figure.frame_locator("iframe").locator("#board > svg")
        board.wait_for()
        figure.locator("input").press("ArrowRight")
        figure.get_by_text("Drei til venstre").click()
        # Capture the print layout synchronously, before a later resize can hide clipping.
        before = board.evaluate("""svg => {
            const frame = svg.parentElement;
            window.size = () => [svg.clientWidth, svg.clientHeight, frame.clientWidth, frame.clientHeight];
            window.screenState = () => [...size(), ...Array.from(svg.querySelectorAll('text'),
                t => [t.textContent, t.getAttribute('x'), t.getAttribute('y')])];
            matchMedia('print').addEventListener('change', e => { if (e.matches) window.paper = size(); });
            return screenState();
        }""")
        page.pdf(format="A4")
        w, h, width, height = board.evaluate("() => window.paper")
        if width >= before[0] or (w, h) != (width, height):
            errors.append(f"{scene}: {w} × {h} i ramme på {width} × {height} på arket")
        if before != board.evaluate("() => screenState()"):
            errors.append(f"{scene}: Figuren endret seg etter utskrift")
    if errors:
        sys.exit("\n".join(errors))
    print("Begge høydeaksene er med på A4. Figurene er uendret etter utskrift.")


if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.getenv("CHROMIUM_EXECUTABLE"))
        check(browser, sys.argv[1].rstrip("/"))
        browser.close()
