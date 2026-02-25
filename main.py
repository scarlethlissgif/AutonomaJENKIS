from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time

service = Service("msedgedriver.exe")
driver = webdriver.Edge(service=service)

driver.get("https://www.saucedemo.com/")
driver.maximize_window()

WebDriverWait(driver, 10).until(EC.presence_of_all_elements_located((By.XPATH, "//input[@placeholder='Username']")))

username_input = driver.find_element(By.XPATH, "//input[@placeholder='Username']")
username_input.send_keys("standard_user")

time.sleep(4)

password_input = driver.find_element(By.XPATH, "//input[contains(@name,'password')]")
password_input.send_keys("secret_sauce")

time.sleep(4)

boton_login = driver.find_element(By.XPATH, "//*[@id='login-button']")
boton_login.click()

WebDriverWait(driver, 10).until(EC.presence_of_all_elements_located((By.XPATH, "//div[contains(text(), 'T-Shirt')]/../../..//button")))

time.sleep(4)

boton_agregar = driver.find_element(By.XPATH, "//div[contains(text(), 'T-Shirt')]/../../..//button")
boton_agregar.click()

time.sleep(4)

boton_agregar = driver.find_element(By.XPATH, "//div[contains(text(), 'Backpack')]/../../..//button")
boton_agregar.click()

time.sleep(4)

boton_agregar = driver.find_element(By.XPATH, "//div[contains(text(), 'light')]/../../..//button")
boton_agregar.click()

time.sleep(4)

boton_agregar = driver.find_element(By.XPATH, "//div[contains(text(), 'Fleece')]/../../..//button")
boton_agregar.click()

time.sleep(4)

boton_login = driver.find_element(By.XPATH, "//*[@id='shopping_cart_container']")
boton_login.click()

time.sleep(5)

checkout = driver.find_element(By.XPATH, "//*[@id='checkout']")
checkout.click()

time.sleep(5)

first = driver.find_element(By.XPATH, "//*[@id='first-name']")
first.send_keys("Kevin")

time.sleep(4)

last = driver.find_element(By.XPATH, "//*[@id='last-name']")
last.send_keys("Alumno")

time.sleep(4)

zipc = driver.find_element(By.XPATH, "//*[@id='postal-code']")
zipc.send_keys("170101")

time.sleep(4)

continue_btn = driver.find_element(By.XPATH, "//*[@id='continue']")
continue_btn.click()

time.sleep(5)

finish = driver.find_element(By.XPATH, "//*[@id='finish']")
finish.click()

time.sleep(15)

input("Presiona ENTER para cerrar...")
driver.quit()