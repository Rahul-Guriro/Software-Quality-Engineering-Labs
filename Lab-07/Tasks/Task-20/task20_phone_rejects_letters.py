# Lab 07 - Task 20: Phone number field must not accept alphabetical characters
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

    phone = driver.find_element(By.ID, "userNumber")
    phone.clear()
    phone.send_keys("abcXYZ!@#")
    time.sleep(1)

    value = phone.get_attribute("value")
    valid = driver.execute_script("return arguments[0].validity.valid;", phone)
    print("Typed: abcXYZ!@#")
    print("Value stored in field:", repr(value))
    print("Field valid (HTML pattern check):", valid)
    print("Message:", phone.get_attribute("validationMessage"))
    print("Border colour:", phone.value_of_css_property("border-color"))

    # PASS if letters were not accepted OR the field is flagged as invalid
    has_letters = any(c.isalpha() for c in value)
    print("RESULT:", "PASS - letters rejected/flagged" if (not has_letters or not valid)
          else "FAIL - letters accepted as valid")

    # Control check: valid 10-digit number
    phone.clear()
    phone.send_keys("3001234567")
    print("Control (3001234567) valid:", driver.execute_script("return arguments[0].validity.valid;", phone))
    driver.save_screenshot(str(SHOTS / "lab07-task-20-output.png"))
finally:
    driver.quit()
