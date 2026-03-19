# no voy hacer html we

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()  

driver.get("https://practicetestautomation.com/practice-test-login/")

espera = WebDriverWait(driver, 10)

cuadro_usurio = espera.until(EC.presence_of_element_located((By.ID, "username")))
cuadro_usurio.send_keys("student")

cuadro_contraseña = driver.find_element(By.ID, "password")
cuadro_contraseña.send_keys("Password123")

boton_enviar = driver.find_element(By.ID, "submit")
boton_enviar.click()

time.sleep(2)

print("si jala el login")

driver.quit()

# segundo 
driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-login/")

espera = WebDriverWait(driver, 10)

cuadro_usuario = espera.until(EC.visibility_of_element_located((By.ID, "username")))
cuadro_usuario.send_keys("usuario_equivocado")

driver.find_element(By.ID, "password").send_keys("Password123")
driver.find_element(By.ID, "submit").click()

mensaje_error = espera.until(EC.visibility_of_element_located((By.ID, "error"))).text

if "username is invalid" in mensaje_error:
    print("Prueba 2 PASADA: La página detecto el usuario falso")
else:
    print("Prueba 2 FALLADA: No se mostro el error esperado")

driver.quit()

#tercero
driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-login/")

espera = WebDriverWait(driver, 10)

cuadro_usuario = espera.until(EC.visibility_of_element_located((By.ID, "username")))
cuadro_usuario.send_keys("student")

driver.find_element(By.ID, "password").send_keys("ClaveSecreta123")
driver.find_element(By.ID, "submit").click()

mensaje_error = espera.until(EC.visibility_of_element_located((By.ID, "error"))).text

if "password is invalid" in mensaje_error:
    print("Prueba 3 PASADA: La página bloqueo la contraseña falsa.")
else:
    print("Prueba 3 FALLADA: No se mostro el error de contraseña.")

driver.quit()