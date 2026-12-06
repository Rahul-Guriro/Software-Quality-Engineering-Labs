# Lab 03 - Exercise 4: Checkbox State Verification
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

    checkbox = driver.find_element(By.ID, "hobbies-checkbox-1")          # hidden input
    label = driver.find_element(By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']")
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", label)

    initial = checkbox.is_selected()
    print("Initial state:", initial)
    label.click()
    after_first = checkbox.is_selected()
    print("State after first click:", after_first, "(changed:", after_first != initial, ")")
    label.click()
    after_second = checkbox.is_selected()
    print("State after second click:", after_second, "(back to original:", after_second == initial, ")")
    driver.save_screenshot(str(SHOTS / "lab03-task-02-output.png"))
finally:
    driver.quit()
