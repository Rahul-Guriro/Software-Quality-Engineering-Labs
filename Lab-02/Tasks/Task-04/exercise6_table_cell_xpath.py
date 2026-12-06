# Lab 02 - Exercise 6: Locate a Table Cell with XPath (2nd td in 3rd tr)
from selenium import webdriver
from selenium.webdriver.common.by import By
from pathlib import Path
SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()
try:
    driver.get("https://www.w3schools.com/html/html_tables.asp")
    cell = driver.find_element(By.XPATH, '//table[@id="customers"]//tr[3]/td[2]')
    print("XPath used: //table[@id=\"customers\"]//tr[3]/td[2]")
    print("Cell text:", cell.text)
    driver.save_screenshot(str(SHOTS / "lab02-task-04-output.png"))
finally:
    driver.quit()
