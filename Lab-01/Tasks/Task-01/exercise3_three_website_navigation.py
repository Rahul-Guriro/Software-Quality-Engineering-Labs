# Lab 01 - Exercise 3: Three Website Navigation
import time
from selenium import webdriver
from pathlib import Path
SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()
driver.maximize_window()
try:
    sites = ["https://www.python.org", "https://www.wikipedia.org", "https://www.selenium.dev"]
    for url in sites:
        driver.get(url)
        time.sleep(1)
        print("Title:", driver.title)
        print("Current URL:", driver.current_url)
    driver.back()
    driver.back()
    print("After back() twice:", driver.title)
    driver.forward()
    print("After forward() once:", driver.title)
    driver.save_screenshot(str(SHOTS / "lab01-task-01-output.png"))
finally:
    driver.quit()
