# No olvides importar el paquete Selenium WebDriver
from selenium import webdriver

driver = webdriver.Chrome()
driver.maximize_window() # Modo de pantalla completa

driver.get('https://www.google.com/')
current_url = driver.current_url
assert driver.current_url == 'https://www.google.com/'