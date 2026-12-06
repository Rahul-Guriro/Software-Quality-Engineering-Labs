# Lab 01 - Exercise 5: Refresh Verification
import time
from selenium import webdriver
from pathlib import Path
SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()
try:
    driver.get("https://www.wikipedia.org")
    title_before = driver.title
    print("Title before refresh:", title_before)
    driver.refresh()
    time.sleep(2)
    title_after = driver.title
    print("Title after refresh:", title_after)
    if title_before == title_after:
        print("Result: title remained the SAME before and after refresh.")
    else:
        print("Result: title CHANGED after refresh.")
    driver.save_screenshot(str(SHOTS / "lab01-task-03-output.png"))
finally:
    driver.quit()
