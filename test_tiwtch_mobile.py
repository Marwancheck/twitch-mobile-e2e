import os
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys


def accept_cookies(driver, wait):
    try:
        wait.until(EC.element_to_be_clickable((By.XPATH, "//button[.='Accept']"))).click()
        time.sleep(1)
    except Exception:
        pass
        
def test_twitch_mobile(driver):
    wait = WebDriverWait(driver, 20)

    driver.get("https://www.twitch.tv/")
    accept_cookies(driver, wait)
    time.sleep(1)
    accept_cookies(driver, wait)

    search_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="root"]/div[2]/a[2]'))
    )
    search_button.click()

    search_input = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, 'input[data-a-target="tw-input"]'))
    )
    search_input.send_keys("StarCraft II")
    search_input.send_keys(Keys.ENTER)

    time.sleep(1)

    driver.execute_script("window.scrollBy(0, 800);")
    time.sleep(1)
    driver.execute_script("window.scrollBy(0, 800);")
    time.sleep(2)

    links = driver.find_elements(By.TAG_NAME, "a")

    for link in links:
        href = link.get_attribute("href")
        if href and "twitch.tv/" in href and "search" not in href:
            link.click()
            break

    time.sleep(5)

    os.makedirs("artifacts", exist_ok=True)
    driver.save_screenshot("artifacts/streamer_page.png")

    assert os.path.exists("artifacts/streamer_page.png")