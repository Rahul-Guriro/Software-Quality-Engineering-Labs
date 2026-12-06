# Lab 01 - Exercise 4: Browser History
import time
from selenium import webdriver
from pathlib import Path
SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()
try:
    for url in ["https://www.python.org", "https://www.wikipedia.org", "https://www.selenium.dev"]:
        driver.get(url)
        time.sleep(1)
    driver.back()
    driver.back()
    print("Title after two Back operations:", driver.title)
    driver.forward()
    print("Title after one Forward operation:", driver.title)
    driver.save_screenshot(str(SHOTS / "lab01-task-02-output.png"))
finally:
    driver.quit()
