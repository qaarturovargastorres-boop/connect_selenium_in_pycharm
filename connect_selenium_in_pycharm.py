from selenium import webdriver
import time

# Activa el controlador del navegador Chrome
driver = webdriver.Chrome()

# Añade un tiempo de espera de 5 segundos
time.sleep(5)

# Cierra la ventana del navegador
driver.quit()