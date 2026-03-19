# no voy hacer html we

from time import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-table/")
espera = WebDriverWait(driver, 10)

espera.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[name='lang'][value='Java']"))).click()
time.sleep(2) 

filas = driver.find_elements(By.CSS_SELECTOR, "tbody tr")
prueba_pasada = True
for fila in filas:
    if fila.is_displayed() and "Java" not in fila.text:
        prueba_pasada = False

print("Jalo" if prueba_pasada else "No jalo")
driver.quit()

#segunda prueba
driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-table/")
espera = WebDriverWait(driver, 10)

espera.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='Intermediate']"))).click()
espera.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='Advanced']"))).click()
time.sleep(2)

filas = driver.find_elements(By.CSS_SELECTOR, "tbody tr")
prueba_pasada = True
for fila in filas:
    if fila.is_displayed() and ("Intermediate" in fila.text or "Advanced" in fila.text):
        prueba_pasada = False

print("2 de si jalo" if prueba_pasada else "2 de no jalo")
driver.quit()

#tercera prueba
driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-table/")
espera = WebDriverWait(driver, 10)

espera.until(EC.element_to_be_clickable((By.ID, "enrollDropdown"))).click()
espera.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "li[data-value='10000']"))).click()
time.sleep(2)

filas = driver.find_elements(By.CSS_SELECTOR, "tbody tr")
prueba_pasada = True
for fila in filas:
    if fila.is_displayed():
        celda_numero = fila.find_element(By.CSS_SELECTOR, "td:nth-child(5)").text
        numero_real = int(celda_numero.replace(",", ""))
        if numero_real < 10000:
            prueba_pasada = False

print("3 de si jalo" if prueba_pasada else "3 de no jalo")
driver.quit()

#cuarta prueba
driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-table/")
espera = WebDriverWait(driver, 10)

espera.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[name='lang'][value='Python']"))).click()

espera.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='Intermediate']"))).click()
espera.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='Advanced']"))).click()

espera.until(EC.element_to_be_clickable((By.ID, "enrollDropdown"))).click()
espera.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "li[data-value='10000']"))).click()
time.sleep(2)

filas = driver.find_elements(By.CSS_SELECTOR, "tbody tr")
prueba_pasada = True
for fila in filas:
    if fila.is_displayed():
        idioma = fila.find_element(By.CSS_SELECTOR, "td:nth-child(3)").text
        nivel = fila.find_element(By.CSS_SELECTOR, "td:nth-child(4)").text
        num = int(fila.find_element(By.CSS_SELECTOR, "td:nth-child(5)").text.replace(",", ""))
        
        if idioma != "Python" or nivel != "Beginner" or num < 10000:
            prueba_pasada = False

print("4 de si jalo" if prueba_pasada else "4 de no jalo")
driver.quit()

driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-table/")
espera = WebDriverWait(driver, 10)

espera.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[name='lang'][value='Python']"))).click()
espera.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='Beginner']"))).click()
espera.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='Intermediate']"))).click()
time.sleep(2)

mensaje_vacio = espera.until(EC.visibility_of_element_located((By.ID, "noData")))

print("4 de si jalo" if mensaje_vacio.is_displayed() else "4 de no jalo")
driver.quit()

#quinta prueba
driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-table/")
espera = WebDriverWait(driver, 10)

espera.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[name='lang'][value='Python']"))).click()
espera.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='Beginner']"))).click()
espera.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='Intermediate']"))).click()
time.sleep(2)

mensaje_vacio = espera.until(EC.visibility_of_element_located((By.ID, "noData")))

print("5 de si jalo" if mensaje_vacio.is_displayed() else "5 de no jalo")
driver.quit()

#sexta prueba
driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-table/")
espera = WebDriverWait(driver, 10)

menu_orden = Select(espera.until(EC.visibility_of_element_located((By.ID, "sortBy"))))
menu_orden.select_by_visible_text("Enrollments")

time.sleep(1) 

filas = driver.find_elements(By.CSS_SELECTOR, "tbody tr")
numeros = []

for fila in filas:
    if fila.is_displayed():
        texto_num = fila.find_element(By.CSS_SELECTOR, "td[data-col='enrollments']").text
        
        num = int(texto_num.replace(",", ""))
        numeros.append(num)

if numeros == sorted(numeros):
    print("7 de si jalo")
else:
    print("7 de no jalo")
driver.quit()

#octava prueba
driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-table/")
espera = WebDriverWait(driver, 10)

menu_orden = Select(espera.until(EC.visibility_of_element_located((By.ID, "sortBy"))))
menu_orden.select_by_visible_text("Course Name")

time.sleep(2)

filas = driver.find_elements(By.CSS_SELECTOR, "tbody tr")
nombres = []

for fila in filas:
    if fila.is_displayed():
        nombre = fila.find_element(By.CSS_SELECTOR, "td[data-col='course']").text
        nombres.append(nombre)

if nombres == sorted(nombres):
    print("8 de si jalo")
else:
    print("8 de no jalo")
driver.quit()