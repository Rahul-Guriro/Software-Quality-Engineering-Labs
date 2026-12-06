# Lab 06 - Task 1: Screenshot of 3 different websites
import time
from selenium import webdriver
from pathlib import Path
SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

sites = {
    "python": "https://www.python.org",
    "wikipedia": "https://www.wikipedia.org",
    "selenium": "https://www.selenium.dev",
}
driver = webdriver.Chrome()
try:
    driver.maximize_window()
    for name, url in sites.items():
        driver.get(url)
        time.sleep(2)
        path = SHOTS / f"{name}_screenshot.png"
        driver.save_screenshot(str(path))
        print(f"Screenshot saved: {path.name}")
    b64 = driver.get_screenshot_as_base64()
    png = driver.get_screenshot_as_png()
    print("Base64 characters:", len(b64))
    print("PNG bytes:", len(png))
finally:
    driver.quit()
