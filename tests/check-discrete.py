"""Build imag2024, serve site/ and run python tests/check-discrete.py http://localhost:8000/imag2024."""
import os
from pathlib import Path
import re
import sys

from playwright.sync_api import sync_playwright


def board(page, name):
    frame = page.locator(f"iframe#discrete-{name}")
    assert frame.get_attribute("sandbox") == "allow-scripts"
    figure = frame.content_frame
    figure.get_by_role("status").wait_for(timeout=30_000)
    return figure


def check_sets(page):
    figure = board(page, "sets")
    for label, plates in [("Union", "1, 2, 3, 4, 5, 6"), ("A uten B", "1, 2"),
                          ("Utenfor A", "5, 6, 7, 8"), ("Nøyaktig én", "1, 2, 5, 6"), ("Snitt", "3, 4")]:
        control = figure.get_by_role("button", name=label, exact=True)
        control.press("Enter")
        assert control.get_attribute("aria-pressed") == "true"
        assert figure.get_by_role("status").inner_text() == f"{label} · {plates}"
    page.evaluate("CTMNav.reveal(document.getElementById('bits'))")
    figure = board(page, "bits")
    assert "101 · Avvist" in figure.get_by_role("status").inner_text()
    for i in range(3):
        figure.get_by_role("button").nth(i).press("Space")
    assert "010 · Tillatt. Treff blant platene: 5, 6." in figure.get_by_role("status").inner_text()


def check_proof(page):
    figure = board(page, "proof")
    buttons = figure.get_by_role("button")
    assert buttons.all_text_contents() == ["A · X = 1", "A · Y = 0", "B · X = 1",
                                           "B · Y = 1", "C · X = 0", "C · Y = 1"]
    status = figure.get_by_role("status")
    assert status.inner_text() == "Leser for hver fil? Ja. Én leser for alle? Nei."
    buttons.nth(4).press("Enter")
    assert status.inner_text() == "Leser for hver fil? Ja. Én leser for alle? Ja."
    for i in (2, 3, 5):
        buttons.nth(i).click()
    assert status.inner_text() == "Leser for hver fil? Nei. Én leser for alle? Nei."


def check_periods(page):
    from math import gcd
    figure = board(page, "periods")
    slider = figure.get_by_role("slider", name="Steglengde")
    assert slider.get_attribute("aria-valuenow") == "6"
    for step in range(1, 16):
        slider.press("Home" if step == 1 else "ArrowRight")
        assert slider.get_attribute("aria-valuenow") == str(step)
        assert f"Steg {step} · Periode {15 // gcd(15, step)}." in figure.get_by_role("status").inner_text()


def check_graphs(page):
    figure = board(page, "graphs")
    method, gate, back, forward = figure.get_by_role("button").all()
    for change, order in [(None, "ABFCED"), (method, "ABCDEF"), (gate, "ABCDE"), (method, "ABCDE")]:
        if change:
            change.press("Enter")
        assert back.is_disabled()
        for _ in order[1:]:
            forward.press("Enter")
        assert forward.is_disabled()
        assert f"Oppdaget {', '.join(order)}." in figure.get_by_role("status").inner_text()
        back.press("Space")
        assert forward.is_enabled()


def check_logic(page):
    figure = board(page, "logic")
    buttons = figure.locator("button")
    previous = "000"
    for number in range(8):
        bits = f"{number:03b}"
        for i in range(3):
            if bits[i] != previous[i]:
                buttons.nth(i).press("Enter")
        result = figure.get_by_role("status").inner_text()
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
    checks = {"sets": check_sets, "logic": check_logic, "proof": check_proof,
              "periods": check_periods, "graphs": check_graphs}
    checks[source.stem.split("-")[-1]](page)
    if source.stem == "discrete-02-logic":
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
