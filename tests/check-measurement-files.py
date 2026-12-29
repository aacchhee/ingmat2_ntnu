"""After serving site/, run python tests/check-measurement-files.py http://localhost:8000/imag2022."""
import os
import sys

from playwright.sync_api import sync_playwright


def check(browser, course):
    page = browser.new_page(viewport={"width": 375, "height": 812})
    page.set_default_timeout(180000)
    page.goto(f"{course}/pages/guide-00-python.html#measurement-csv", wait_until="domcontentloaded")
    page.wait_for_function("globalThis.qpyodideStartupPhaseDone && globalThis.qpyodideCellsReady")
    cells = page.evaluate("globalThis.qpyodideCellDetails")
    enabled = {c["options"]["label"]: c["code"] for c in cells if c["options"].get("files")}
    assert set(enabled) == {"guide-python-read-csv", "guide-python-select-rows"}
    assert page.locator(".qpyodide-files").count() == 2

    def open_panel(topic):
        page.evaluate("id => CTMNav.reveal(document.getElementById(id))", topic)
        step = page.locator(f"#{topic}[open]")
        panel = step.locator(".qpyodide-files")
        panel.locator("summary").click()
        assert panel.locator("input").get_attribute("accept") == ".csv"
        assert page.evaluate("document.documentElement.scrollWidth") <= 375
        return step, panel

    def run(step, code):
        # Focus the first visible line even when the editor scrolls horizontally.
        step.locator(".monaco-editor .view-line").first.click(position={"x": 5, "y": 8})
        page.keyboard.press("Control+a")
        page.keyboard.insert_text(code)
        page.wait_for_function("code => monaco.editor.getModels().some(m => m.getValue() === code)",
                               arg=code, timeout=10000)
        step.locator(".qpyodide-button-run").first.click()

    reader, files = open_panel("measurement-csv")
    with page.expect_file_chooser() as event:
        files.get_by_role("button", name="Åpne fil").click()
    event.value.set_files({"name": "måling.csv", "mimeType": "text/csv",
                           "buffer": b"\xef\xbb\xbftid_s;nivaa_cm\r\n1;3,5\r\n2;7,512\r\n5;8,0\r\n9;1,0\r\n"})
    files.locator("select").select_option("måling.csv")
    read = enabled["guide-python-read-csv"]
    run(reader, read.replace('filnavn = ""', 'filnavn = "måling.csv"'))
    reader.locator(".qpyodide-output-code-area").filter(has_text="7.512").wait_for()

    selection, results = open_panel("measurement-selection")
    # Follow the instructions for using the imported data instead of the sample array.
    select = enabled["guide-python-select-rows"]
    select = select[:select.index("data = np.array")] + select[select.index("t = data"):]
    run(selection, select.replace('utfil = ""', 'utfil = "utvalg.csv"'))
    results.locator("select").select_option("utvalg.csv")
    with page.expect_download() as event:
        results.get_by_role("button", name="Last ned fil").click()
    assert event.value.suggested_filename == "utvalg.csv"
    assert event.value.path().read_text(encoding="utf-8").splitlines() == [
        "tid_s;nivaa_cm", "2.0;7.512", "5.0;8.0",
    ]
    page.evaluate("CTMNav.reveal(document.getElementById('measurement-csv'))")
    run(reader, read.replace('filnavn = ""', 'filnavn = "utvalg.csv"'))
    reader.locator(".qpyodide-output-code-area").filter(has_text="(2, 2)").wait_for()
    print("Filvalg, innlesing, nedlasting og ny innlesing av utvalget er kontrollert.")


if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.getenv("CHROMIUM_EXECUTABLE"))
        check(browser, sys.argv[1].rstrip("/"))
        browser.close()
