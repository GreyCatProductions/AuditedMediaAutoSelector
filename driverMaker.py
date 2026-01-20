from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.firefox_profile import FirefoxProfile

GECOKDRIVER_PATH = "/snap/bin/geckodriver"

def makeDriver():
    options = Options()
    service = Service(GECOKDRIVER_PATH)

    driver = webdriver.Firefox(service=service, options=options)
    return driver
