# Lab 07 - Task 21: Password confirmation mismatch
# DemoQA's practice form has no password fields, so this task uses a registration page that does.
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pathlib import Path
SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://practice.expandtesting.com/register")

    driver.find_element(By.ID, "username").send_keys("testuser_sqe_lab")
    driver.find_element(By.ID, "password").send_keys("Password@123")
    driver.find_element(By.ID, "confirmPassword").send_keys("DifferentPass@456")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    msg = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".alert, #flash"))
    )
    time.sleep(1)
    print("Error message displayed:", msg.text.strip())
    print("RESULT:", "PASS - mismatch detected" if "match" in msg.text.lower()
          else "CHECK - message does not mention a mismatch")
    driver.save_screenshot(str(SHOTS / "lab07-task-21-output.png"))
finally:
    driver.quit()
