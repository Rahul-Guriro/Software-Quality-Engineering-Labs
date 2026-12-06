# Lab 06 - Task 2: Screenshot of only the header section of a website
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pathlib import Path
SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://www.python.org")
    header = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "header"))
    )
    time.sleep(1)
    path = SHOTS / "header_element_screenshot.png"
    header.screenshot(str(path))
    print("Element (header) screenshot saved:", path.name)
finally:
    driver.quit()
