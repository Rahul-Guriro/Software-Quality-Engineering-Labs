# Lab 02 - Exercise 3: Count Links on Wikipedia
from selenium import webdriver
from selenium.webdriver.common.by import By
from pathlib import Path
SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()
try:
    driver.get("https://www.wikipedia.org")
    links = driver.find_elements(By.TAG_NAME, "a")
    print("Total links found:", len(links))
    driver.save_screenshot(str(SHOTS / "lab02-task-01-output.png"))
finally:
    driver.quit()
