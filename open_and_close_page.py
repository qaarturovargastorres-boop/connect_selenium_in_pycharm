from selenium import webdriver

driver = webdriver.Chrome()
driver.maximize_window()

# Open the test stand page
driver.get('https://around-v1.nm.tripleten-services.com/signin?lng=es.')
current_url = driver.current_url
# Comprobar que /signin se agrega a la URL
assert '/signin' in driver.current_url
# Cerrar el navegador
driver.quit()