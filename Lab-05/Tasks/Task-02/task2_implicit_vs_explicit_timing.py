# Lab 05 - Task 2: Compare implicit vs explicit wait timing
# NOTE: each wait type uses its OWN driver so the two waits are never mixed.
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pathlib import Path
SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)
RESULTS = Path(__file__).resolve().parents[2] / "Output" / "results"
RESULTS.mkdir(parents=True, exist_ok=True)

URL = "https://demoqa.com/dynamic-properties"
LOCATOR = (By.ID, "visibleAfter")   # element is added to the DOM after ~5 seconds

# ---- Implicit wait ----
d1 = webdriver.Chrome()
try:
    d1.implicitly_wait(10)
    d1.get(URL)
    start = time.time()
    d1.find_element(*LOCATOR)
    implicit_time = time.time() - start
    print(f"Implicit wait : element located in {implicit_time:.2f} seconds")
finally:
    d1.quit()

# ---- Explicit wait ----
d2 = webdriver.Chrome()
try:
    d2.get(URL)
    start = time.time()
    WebDriverWait(d2, 15).until(EC.visibility_of_element_located(LOCATOR))
    explicit_time = time.time() - start
    print(f"Explicit wait : element visible in   {explicit_time:.2f} seconds")
    d2.save_screenshot(str(SHOTS / "lab05-task-02-output.png"))
finally:
    d2.quit()

comparison = f"""# Lab 05 - Implicit vs Explicit Wait Comparison

| Wait type | Time to locate #visibleAfter |
|-----------|------------------------------|
| Implicit  | {implicit_time:.2f} s |
| Explicit  | {explicit_time:.2f} s |

## Observation
- Both waits needed roughly the same time (~5 s) because the element is added after a fixed delay.
- Implicit wait is a global setting: it only polls for the element to exist in the DOM, for every find_element call.
- Explicit wait targets one specific condition (visible, clickable, text present, ...), so it is more precise and
  is the preferred approach for dynamic pages.
- Implicit and explicit waits should not be mixed in the same test because their timings combine unpredictably.
"""
(RESULTS / "task-02-wait-comparison.md").write_text(comparison, encoding="utf-8")
print("Comparison saved to Output/results/task-02-wait-comparison.md")
