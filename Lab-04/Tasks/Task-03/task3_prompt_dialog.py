# Lab 04 - Task 3: Prompt dialog - enter name and verify response text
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

YOUR_NAME = "Your Name"   # <-- change to your own name

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://demoqa.com/alerts")
    remove_ads(driver)
    driver.find_element(By.ID, "promtButton").click()   # note: id is spelled 'promtButton' on DemoQA
    WebDriverWait(driver, 10).until(EC.alert_is_present())
    prompt = driver.switch_to.alert
    print("Prompt message:", prompt.text)
    prompt.send_keys(YOUR_NAME)
    prompt.accept()
    result = driver.find_element(By.ID, "promptResult")
    print("Prompt response:", result.text)
    print("Name appears in response:", YOUR_NAME in result.text)
    driver.save_screenshot(str(SHOTS / "lab04-task-03-output.png"))
finally:
    driver.quit()
