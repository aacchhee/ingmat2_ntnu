"""After serving site/, run python tests/check-measurement-files.py http://localhost:8000/imag2022."""
import os
import sys
import zipfile

from playwright.sync_api import sync_playwright


def check(browser, course):
    page = browser.new_page(viewport={"width": 375, "height": 812})
    page.set_default_timeout(180000)

    def ready():
        page.wait_for_function("globalThis.qpyodideStartupPhaseDone && globalThis.qpyodideCellsReady")

    page.goto(f"{course}/pages/guide-00-python.html#measurement-csv", wait_until="domcontentloaded")
    ready()
    cells = page.evaluate("globalThis.qpyodideCellDetails")
    enabled = {c["options"]["label"]: c["code"] for c in cells if c["options"].get("files")}
    assert set(enabled) == {"guide-python-read-csv", "guide-python-select-rows"}
    for cell in cells:
        if policy := cell["options"].get("files"):
            assert policy == {"extensions": ["csv"], "maxMiB": 10, "totalMiB": 50, "persist": True}
    assert page.locator(".qpyodide-files").count() == 2

    def open_panel(topic):
        page.evaluate("id => CTMNav.reveal(document.getElementById(id))", topic)
        step = page.locator(f"#{topic}[open]")
        panel = step.locator(".qpyodide-files")
        if not panel.evaluate("panel => panel.open"):
            panel.locator("summary").click()
        assert page.evaluate("document.documentElement.scrollWidth") <= 375
        return step, panel

    def run(step, code):
        # Mobile layouts can scroll the caret out of view. Edit this cell via Monaco's API.
        step.locator(".monaco-editor").first.wait_for()
        step.evaluate("""(step, code) => {
            const editor = monaco.editor.getEditors().find(e => step.contains(e.getDomNode()));
            editor.setValue(code);
        }""", code)
        step.locator(".qpyodide-button-run").first.click()

    def row(panel, name):
        return panel.get_by_role("checkbox", name=name, exact=True)

    def used(panel):
        return panel.locator("meter").evaluate("meter => meter.value")

    def restored(panel, expected):
        for name in expected:
            row(panel, name).wait_for()
        assert set(panel.locator(".qpyodide-files-list input").evaluate_all(
            "inputs => inputs.map(input => input.value)"
        )) == set(expected)
        assert used(panel) == sum(len(data) for data in expected.values())
        assert "lagres i denne nettleseren" in panel.inner_text()

    reader, files = open_panel("measurement-csv")
    assert files.locator("meter").evaluate("meter => meter.max") == 50 * 1024 * 1024
    original = b"\xef\xbb\xbftid_s;nivaa_cm\r\n1;3,5\r\n2;7,512\r\n5;8,0\r\n9;1,0\r\n"
    other = b"tid_s;nivaa_cm\n2;9,5\n"
    with page.expect_file_chooser() as event:
        files.get_by_role("button", name="Åpne filer").click()
    assert event.value.element.get_attribute("accept") == ".csv"
    assert event.value.is_multiple()
    event.value.set_files([
        {"name": "måling.csv", "mimeType": "text/csv", "buffer": original},
        {"name": "andre.csv", "mimeType": "text/csv", "buffer": other},
    ])
    page.locator("input[type=file]").wait_for(state="detached")
    row(files, "måling.csv").wait_for()
    assert used(files) == len(original) + len(other)
    data = page.evaluate_handle("""() => {
        const drop = new DataTransfer();
        drop.items.add(new File(['test'], 'andre.csv'));
        return drop;
    }""")
    files.dispatch_event("dragover", {"dataTransfer": data})
    files.dispatch_event("drop", {"dataTransfer": data})
    row(files, "andre-2.csv").wait_for()
    assert used(files) == len(original) + len(other) + 4
    assert page.evaluate("document.documentElement.scrollWidth") <= 375
    inputs = {"måling.csv": original, "andre.csv": other, "andre-2.csv": b"test"}
    page.reload(wait_until="domcontentloaded")
    ready()
    reader, files = open_panel("measurement-csv")
    restored(files, inputs)
    read = enabled["guide-python-read-csv"]
    run(reader, read.replace('filnavn = ""', 'filnavn = "måling.csv"'))
    reader.locator(".qpyodide-output-code-area").filter(has_text="7.512").wait_for()

    selection, results = open_panel("measurement-selection")
    # Follow the instructions for using the imported data instead of the sample array.
    select = enabled["guide-python-select-rows"]
    select = select[:select.index("data = np.array")] + select[select.index("t = data"):]
    run(selection, select.replace('utfil = ""', 'utfil = "utvalg.csv"'))
    row(results, "utvalg.csv").check()
    with page.expect_download() as event:
        results.get_by_role("button", name="Last ned fil").click()
    assert event.value.suggested_filename == "utvalg.csv"
    exported = event.value.path().read_bytes()
    assert exported.decode().splitlines() == [
        "tid_s;nivaa_cm", "2.0;7.512", "5.0;8.0",
    ]
    # Replace the worker without reloading the page. Include Python output in the check.
    page.evaluate("async () => { await mainPyodide.restart(); }")
    ready()
    selection, results = open_panel("measurement-selection")
    restored(results, {**inputs, "utvalg.csv": exported})
    row(results, "utvalg.csv").check()
    row(results, "måling.csv").check()
    with page.expect_download() as event:
        results.get_by_role("button", name="Last ned ZIP").click()
    assert event.value.suggested_filename == "files.zip"
    with zipfile.ZipFile(event.value.path()) as archive:
        assert sorted(archive.namelist()) == ["måling.csv", "utvalg.csv"]
        assert archive.read("måling.csv") == original
        assert archive.read("utvalg.csv") == exported
    assert page.evaluate("document.documentElement.scrollWidth") <= 375

    page.evaluate("CTMNav.reveal(document.getElementById('measurement-csv'))")
    run(reader, read.replace('filnavn = ""', 'filnavn = "utvalg.csv"'))
    reader.locator(".qpyodide-output-code-area").filter(has_text="(2, 2)").wait_for()
    row(files, "utvalg.csv").wait_for()
    row(files, "Velg alle").check()
    row(files, "utvalg.csv").uncheck()
    delete = files.get_by_role("button", name="Slett")
    page.once("dialog", lambda dialog: dialog.dismiss())
    delete.click()
    assert used(files) == len(exported) + len(original) + len(other) + 4
    page.once("dialog", lambda dialog: dialog.accept())
    delete.click()
    row(files, "måling.csv").wait_for(state="detached")
    assert used(files) == len(exported)
    page.evaluate("CTMNav.reveal(document.getElementById('measurement-selection'))")
    row(results, "måling.csv").wait_for(state="detached")
    assert used(results) == len(exported)
    # A reload must not bring deleted files back. Read the remaining file in Python.
    page.reload(wait_until="domcontentloaded")
    ready()
    reader, files = open_panel("measurement-csv")
    restored(files, {"utvalg.csv": exported})
    run(reader, read.replace('filnavn = ""', 'filnavn = "utvalg.csv"'))
    reader.locator(".qpyodide-output-code-area").filter(has_text="7.512").wait_for()
    # The shared reader expects Measurement CSV, unlike the semicolon example above.
    with page.expect_file_chooser() as event:
        files.get_by_role("button", name="Åpne filer").click()
    event.value.set_files({"name": "puls.csv", "mimeType": "text/csv",
                           "buffer": b"elapsed_ms,x_cm\n0,1.5\n150,3.5\n450,7.0\n"})
    row(files, "puls.csv").wait_for()
    page.evaluate("CTMNav.reveal(document.getElementById('measurement-recording'))")
    recording = page.locator("#measurement-recording[open]")
    example = next(c["code"] for c in cells if c["options"]["label"] == "guide-python-recording")
    run(recording, example.replace('opptak = ""', 'opptak = "puls.csv"'))
    output = recording.locator(".qpyodide-output-code-area")
    for result in ("Tid (s): [0.", "Posisjon (cm): [1.5 3.5 7.", "Intervaller (s): [0.15 0.3"):
        output.filter(has_text=result).wait_for()
    print("Filvalg, dra og slipp, plassbruk, CSV, ZIP, omstart, ny innlasting og sletting er kontrollert.")


if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.getenv("CHROMIUM_EXECUTABLE"))
        check(browser, sys.argv[1].rstrip("/"))
        browser.close()
