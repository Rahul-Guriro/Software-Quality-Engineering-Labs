# Lab 01 - Exercise 6: Complete Navigation Test
import time
from selenium import webdriver
from pathlib import Path
SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://www.python.org")
    print("Site 1 Title:", driver.title)
    print("Site 1 URL:", driver.current_url)
    time.sleep(1)
    driver.get("https://www.wikipedia.org")
    print("Site 2 Title:", driver.title)
    print("Site 2 URL:", driver.current_url)
    time.sleep(1)
    driver.back()
    print("After Back:", driver.title)
    driver.forward()
    print("After Forward:", driver.title)
    driver.refresh()
    time.sleep(1)
    print("After Refresh:", driver.title)
    driver.save_screenshot(str(SHOTS / "lab01-task-04-output.png"))
finally:
    driver.quit()
