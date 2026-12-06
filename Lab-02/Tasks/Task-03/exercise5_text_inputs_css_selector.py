# Lab 02 - Exercise 5: Find Text Inputs with CSS Selector
from selenium import webdriver
from selenium.webdriver.common.by import By
from pathlib import Path
SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()
try:
    driver.get("https://www.w3schools.com/html/html_forms.asp")
    inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="text"]')
    print("Number of text inputs found:", len(inputs))
    for i, el in enumerate(inputs, start=1):
        print(f"Input {i}: id={el.get_attribute('id')}, name={el.get_attribute('name')}")
    driver.save_screenshot(str(SHOTS / "lab02-task-03-output.png"))
finally:
    driver.quit()
