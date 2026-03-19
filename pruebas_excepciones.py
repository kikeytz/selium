#no html we que hueva

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-exceptions/")

espera = WebDriverWait(driver, 10)

driver.find_element(By.ID, "add_btn").click()

cuadro_fila_2 = espera.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#row2 input")))

cuadro_fila_2.send_keys("hamburguesa")

print("Prueba 1 PASADA: segun ya se agrego la fila 2")
driver.quit()

#segunda Prueba
driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-exceptions/")
espera = WebDriverWait(driver, 10)

driver.find_element(By.ID, "edit_btn").click()

cuadro_fila_1 = espera.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#row1 input")))

cuadro_fila_1.clear()
cuadro_fila_1.send_keys("sushi")

driver.find_element(By.ID, "save_btn").click()

mensaje_confirmacion = espera.until(EC.visibility_of_element_located((By.ID, "confirmation"))).text

if "saved" in mensaje_confirmacion:
    print("Prueba 2 PASADA: ya la pudo activar y guardar")
else:
    print("Prueba 2 FALLADA")

driver.quit()

#tercera prueba
driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-exceptions/")
espera = WebDriverWait(driver, 10)

driver.find_element(By.ID, "edit_btn").click()

cuadro_fila_1 = espera.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#row1 input")))

cuadro_fila_1.clear()
cuadro_fila_1.send_keys("Tacos")

texto_actual = cuadro_fila_1.get_attribute("value")

if texto_actual == "Tacos":
    print("Prueba 3 PASADA: se desbloquea ")
else:
    print("Prueba 3 FALLADA.")

driver.quit()

#cuarta prueba
driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-exceptions/")
espera = WebDriverWait(driver, 10)

driver.find_element(By.ID, "add_btn").click()

texto_desaparecido = espera.until(EC.invisibility_of_element_located((By.ID, "instructions")))

if texto_desaparecido:
    print("Prueba 4 PASADA: se fueron")
else:
    print("Prueba 4 FALLADA.")

driver.quit()

#quinta prueba
driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-exceptions/")
espera = WebDriverWait(driver, 10)

espera_larga = WebDriverWait(driver, 6)

driver.find_element(By.ID, "add_btn").click()

cuadro_fila_2 = espera_larga.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#row2 input")))

if cuadro_fila_2.is_displayed():
    print("Prueba 5 PASADA: se espero el don")
else:
    print("Prueba 5 FALLADA.")

driver.quit()

