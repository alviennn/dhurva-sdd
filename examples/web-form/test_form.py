import os
from pathlib import Path
import unittest

from playwright.sync_api import expect, sync_playwright


ENTRY = Path(__file__).with_name("index.html").resolve().as_uri()


class TitlePreviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        runtime = sync_playwright().start()
        cls.addClassCleanup(runtime.stop)
        cls.browser = runtime.chromium.launch()
        cls.addClassCleanup(cls.browser.close)

    def screenshot(self, page, name):
        directory = os.getenv("SDD_WEB_EVIDENCE_DIR")
        if directory:
            destination = Path(directory)
            destination.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=destination / f"{name}.png")

    def verify_viewport(self, viewport_name, width, height):
        with self.browser.new_context(viewport={"width": width, "height": height}) as context:
            page = context.new_page()
            page.goto(ENTRY)
            title = page.get_by_role("textbox", name="Judul")
            submit = page.get_by_role("button", name="Pratinjau")
            status = page.get_by_role("status")
            error = page.get_by_role("alert")

            title.fill("Agenda tim")
            submit.click()
            expect(status).to_have_text("Pratinjau judul: Agenda tim")
            expect(status).to_be_in_viewport()
            self.screenshot(page, f"{viewport_name}-success")

            title.fill("   ")
            submit.click()
            expect(error).to_have_text("Isi judul sebelum membuat pratinjau.")
            expect(error).to_be_in_viewport()
            expect(status).to_be_empty()
            expect(title).to_be_focused()
            expect(title).to_have_attribute("aria-invalid", "true")
            self.screenshot(page, f"{viewport_name}-error")

            title.fill("Agenda revisi")
            title.press("Enter")
            expect(status).to_have_text("Pratinjau judul: Agenda revisi")
            expect(status).to_be_in_viewport()
            expect(error).to_be_empty()
            self.assertIsNone(title.get_attribute("aria-invalid"))
            self.screenshot(page, f"{viewport_name}-recovered")

    def test_desktop(self):
        self.verify_viewport("desktop", 1440, 900)

    def test_mobile(self):
        self.verify_viewport("mobile", 375, 812)
