# Lab 05 - Task 1: Explicit waits on DemoQA dynamic properties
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
    driver.get("https://demoqa.com/dynamic-properties")
    remove_ads(driver)
    wait = WebDriverWait(driver, 15)

    # 1) Button enabled after 5 seconds
    btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
    btn.click()
    print("'Will enable 5 seconds' button clicked after it became clickable.")

    # 2) Button whose text colour changes after 5 seconds
    wait.until(lambda d: "text-danger" in d.find_element(By.ID, "colorChange").get_attribute("class"))
    color_btn = driver.find_element(By.ID, "colorChange")
    color_btn.click()
    print("'Color Change' button clicked after colour changed:", color_btn.value_of_css_property("color"))

    # 3) Button that becomes visible after 5 seconds
    visible_btn = wait.until(EC.visibility_of_element_located((By.ID, "visibleAfter")))
    visible_btn.click()
    print("'Visible After 5 Seconds' button became visible and was clicked:", visible_btn.text)
    driver.save_screenshot(str(SHOTS / "lab05-task-01-output.png"))
finally:
    driver.quit()
