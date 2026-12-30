"""Build imag2024, serve site/ and run python tests/check-discrete.py http://localhost:8000/imag2024."""
import os
from pathlib import Path
import re
import sys

from playwright.sync_api import sync_playwright


def check_logic(page):
    figure = page.locator('[data-discrete="logic"]')
    buttons = figure.locator("button")
    previous = "000"
    for number in range(8):
        bits = f"{number:03b}"
        for i in range(3):
            if bits[i] != previous[i]:
                buttons.nth(i).press("Enter")
        result = figure.locator(".readout").inner_text()
        assert bits in result and ("Avvik!" in result) == (bits in ("101", "111")), result
        previous = bits


def check_chapter(page, url, source):
    tabs = re.findall(r"^## .*?\{#([\w-]+)", source.read_text(encoding="utf-8"), re.M)
    assert len(tabs) == 6, source
    page.goto(f"{url}/pages/{source.stem}.html", wait_until="domcontentloaded")
    modes = page.locator("#title-block-header .ctm-modes")
    modes.wait_for()
    assert modes.locator("button").all_text_contents() == ["Hovedløp", "Gå i dybden"]
    assert page.locator(".foundation-intro > p").count() == 1
    assert not page.locator(".foundation-intro a").count()
    assert not page.get_by_text(re.compile("Til prosjektet|Rediger fanen")).count()
    page.evaluate("MathJax.startup.promise")
    page.evaluate("document.fonts.ready")
    steps = page.locator("details.reading-step")
    assert steps.count(), source
    modes.locator('[data-mode="reading"]').press("Enter")
    assert steps.count() == page.locator("details.reading-step[open]").count()
    if source.stem == "discrete-02-logic":
        check_logic(page)
        truth = page.locator(".tab-pane:has(#truth)")
        assert truth.locator("#equivalence, #de-morgan, #dnf").evaluate_all(
            "sections => sections.map(section => section.id)"
        ) == ["equivalence", "de-morgan", "dnf"]
        assert not truth.locator("details #de-morgan").count()
        page.evaluate("CTMNav.reveal(document.getElementById('de-morgan'))")
        page.locator(".tab-pane.active #truth").wait_for(state="attached")
    for width in (375, 1280):
        page.set_viewport_size({"width": width, "height": 900})
        for tab in tabs:
            page.evaluate("id => CTMNav.reveal(document.getElementById(id))", tab)
            page.locator(f".tab-pane.active #{tab}").wait_for(state="attached")
            page.evaluate("document.fonts.ready")
            actual = page.evaluate("document.documentElement.scrollWidth")
            assert actual <= width, (source.stem, tab, width, actual)
    assert not page.locator("mjx-merror").count(), source
    modes.locator('[data-mode="lecture"]').press("Space")
    assert not page.locator("details.reading-step[open]").count()
    print(f"{source.stem} OK")


if __name__ == "__main__":
    chapters = Path(__file__).resolve().parents[1] / "modules/discrete/g2024"
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=os.getenv("CHROMIUM_EXECUTABLE"))
        page = browser.new_page(service_workers="block")
        page.set_default_timeout(150_000)
        for source in sorted(chapters.glob("*.qmd")):
            check_chapter(page, sys.argv[1].rstrip("/"), source)
        browser.close()
