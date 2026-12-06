# Lab 03 - Exercise 3: Registration Form Basics (DemoQA)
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

    driver.find_element(By.ID, "firstName").send_keys("Ali")
    driver.find_element(By.ID, "lastName").send_keys("Khan")
    driver.find_element(By.ID, "userEmail").send_keys("ali.khan@example.com")
    # The radio input is visually hidden, so click its label
    driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']").click()
    driver.find_element(By.ID, "userNumber").send_keys("3001234567")
    time.sleep(1)

    # Verify entered values
    print("First name :", driver.find_element(By.ID, "firstName").get_attribute("value"))
    print("Last name  :", driver.find_element(By.ID, "lastName").get_attribute("value"))
    print("Email      :", driver.find_element(By.ID, "userEmail").get_attribute("value"))
    print("Male radio selected:", driver.find_element(By.ID, "gender-radio-1").is_selected())
    print("Mobile     :", driver.find_element(By.ID, "userNumber").get_attribute("value"))
    driver.save_screenshot(str(SHOTS / "lab03-task-01-output.png"))
finally:
    driver.quit()
