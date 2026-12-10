import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

APP_URL = os.getenv("APP_URL", "http://web-app:5000")


def get_driver():
    opts = Options()
    opts.add_argument("--headless")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(options=opts)


def test_homepage_loads():
    driver = get_driver()
    try:
        driver.get(APP_URL)
        time.sleep(1)
        assert "Student Task Manager" in driver.page_source
    finally:
        driver.quit()


def test_add_task_persists_in_db():
    driver = get_driver()
    try:
        driver.get(APP_URL)
        inp = driver.find_element(By.ID, "taskInput")
        btn = driver.find_element(By.ID, "addBtn")
        inp.send_keys("Complete CSC336 Jenkins Pipeline")
        btn.click()
        time.sleep(1)
        assert "Complete CSC336 Jenkins Pipeline" in driver.page_source
    finally:
        driver.quit()
