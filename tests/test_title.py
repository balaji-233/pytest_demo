#!/usr/bin/python3
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

#from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope="class")
def driver():
    options = Options()
    options.add_argument("--headless")  # Run Chrome in headless mode
    options.add_argument("--disable-gpu")  # Optional: for Windows
    options.add_argument("--window-size=1920,1080")  # Optional: set viewport size

    service = Service(executable_path='/usr/local/bin/chromedriver-linux64/chromedriver')
    # driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    #driver = webdriver.Chrome(service=service)
    driver = webdriver.Chrome(service=service,options=options)
    yield driver
    driver.quit()

def test_ott_title(driver):
    driver.get("https://www.ottplay.com/")
    print(driver.title)
    time.sleep(3)

    #element = driver.find_element(By.LINK_TEXT, "Web Stories")
    #element.click()
    #time.sleep(3)

    #element = driver.find_element(By.LINK_TEXT, "Reviews")
    #element.click()
    #time.sleep(3)



