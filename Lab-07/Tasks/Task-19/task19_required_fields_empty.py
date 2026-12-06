# Lab 07 - Task 19: Submit registration form with all required fields empty
import time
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

    submit_btn = driver.find_element(By.ID, "submit")
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", submit_btn)
    driver.execute_script("arguments[0].click();", submit_btn)
    time.sleep(1)

    for field_id in ["firstName", "lastName", "userNumber"]:
        el = driver.find_element(By.ID, field_id)
        valid = driver.execute_script("return arguments[0].validity.valid;", el)
        print(f"[{field_id}] border-color = {el.value_of_css_property('border-color')} | "
              f"valid = {valid} | message = '{el.get_attribute('validationMessage')}'")

    # Gender radio group is also required
    gender_invalid = driver.execute_script(
        "return !document.getElementById('gender-radio-1').validity.valid;")
    print("Gender group flagged invalid:", gender_invalid)

    modal = driver.find_elements(By.ID, "example-modal-sizes-title-lg")
    print("Form submitted successfully (should be False):", len(modal) > 0)
    driver.save_screenshot(str(SHOTS / "lab07-task-19-output.png"))
finally:
    driver.quit()
