# Lab 03 - Exercise 5: Radio Button Selection
from selenium import webdriver
from selenium.webdriver.common.by import By
from pathlib import Path
SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

def remove_ads(driver):
    # DemoQA shows ads/footers that can intercept clicks
    driver.execute_script("""
        ['fixedban','adplus-anchor'].forEach(function(i){var e=document.getElementById(i); if(e) e.remove();});
        var f=document.querySelector('footer'); if(f) f.remove();
    """)

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://demoqa.com/automation-practice-form")
    remove_ads(driver)

    ids = ["gender-radio-1", "gender-radio-2", "gender-radio-3"]
    names = {"gender-radio-1": "Male", "gender-radio-2": "Female", "gender-radio-3": "Other"}

    def states():
        return {names[i]: driver.find_element(By.ID, i).is_selected() for i in ids}

    print("Available options:", list(names.values()))
    print("Initial states:", states())

    driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']").click()
    print("After selecting Male  :", states())

    driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-2']").click()
    s = states()
    print("After selecting Female:", s)
    print("Only one option selected:", sum(s.values()) == 1)
    driver.save_screenshot(str(SHOTS / "lab03-task-03-output.png"))
finally:
    driver.quit()
