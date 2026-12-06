# Lab 03 - Exercise 6: Dropdown Selection (standard HTML select)
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pathlib import Path
SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()
try:
    driver.get("https://the-internet.herokuapp.com/dropdown")
    select = Select(driver.find_element(By.ID, "dropdown"))

    select.select_by_visible_text("Option 1")
    print("Selected by visible text:", select.first_selected_option.text)

    select.select_by_index(2)
    print("Selected by index (2):", select.first_selected_option.text)

    select.select_by_value("1")
    print("Selected by value ('1'):", select.first_selected_option.text)
    driver.save_screenshot(str(SHOTS / "lab03-task-04-output.png"))
finally:
    driver.quit()
