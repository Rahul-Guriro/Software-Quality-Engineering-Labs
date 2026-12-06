# Lab 06 - Task 3: Automatically save a timestamped screenshot on every test failure
import functools
import unittest
from datetime import datetime
from selenium import webdriver
from pathlib import Path
SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)


def screenshot_on_failure(test):
    """Decorator: save a timestamped screenshot whenever the test fails/errors."""
    @functools.wraps(test)
    def wrapper(self, *args, **kwargs):
        try:
            return test(self, *args, **kwargs)
        except Exception:
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = SHOTS / f"failure_{test.__name__}_{stamp}.png"
            self.driver.save_screenshot(str(path))
            print(f"\nFailure screenshot saved: {path.name}")
            raise
    return wrapper


class ScreenshotTest(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    @screenshot_on_failure
    def test_page_title_passes(self):
        self.driver.get("https://www.google.com")
        self.assertIn("Google", self.driver.title)

    @screenshot_on_failure
    def test_page_title_fails_on_purpose(self):
        # Deliberately wrong expectation so a failure screenshot is produced as evidence
        self.driver.get("https://www.python.org")
        self.assertIn("This Text Is Not In The Title", self.driver.title)

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
