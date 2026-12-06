# Lab 02 - Exercise 4: Locate a Username Field using multiple strategies
from selenium import webdriver
from selenium.webdriver.common.by import By
from pathlib import Path
SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()
try:
    driver.get("https://the-internet.herokuapp.com/login")

    by_id = driver.find_element(By.ID, "username")
    print("Success: username field found using By.ID")

    by_name = driver.find_element(By.NAME, "username")
    print("Success: username field found using By.NAME")

    by_css = driver.find_element(By.CSS_SELECTOR, "input#username")
    print("Success: username field found using By.CSS_SELECTOR")

    by_xpath = driver.find_element(By.XPATH, '//input[@name="username"]')
    print("Success: username field found using By.XPATH")

    print("All strategies returned the same element:", by_id == by_name == by_css == by_xpath)
    driver.save_screenshot(str(SHOTS / "lab02-task-02-output.png"))
finally:
    driver.quit()
