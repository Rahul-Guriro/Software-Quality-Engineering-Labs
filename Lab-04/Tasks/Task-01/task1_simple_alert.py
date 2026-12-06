# Lab 04 - Task 1: Simple Alert
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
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
    driver.get("https://demoqa.com/alerts")
    remove_ads(driver)
    driver.find_element(By.ID, "alertButton").click()
    WebDriverWait(driver, 10).until(EC.alert_is_present())
    alert = driver.switch_to.alert
    print("Alert text:", alert.text)
    alert.accept()
    print("Alert accepted.")
    driver.save_screenshot(str(SHOTS / "lab04-task-01-output.png"))
finally:
    driver.quit()
