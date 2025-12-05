import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Correction des majuscules et de l'orthographe
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

url = "https://www.selenium.dev/selenium/web/web-form.html"
driver.get(url)
time.sleep(5)
driver.close()
