from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from bs4 import BeautifulSoup
import time
import re


def auto_check(calle, numero):
    driver = webdriver.Chrome()
    driver.get("https://servayto.madrid.es/CONEX_FTCONSULTAEXP/#/")
    driver.fullscreen_window()

    driver.find_element(By.CSS_SELECTOR,".iam-button-burger").click()
    time.sleep(1)
    driver.find_element(By.CSS_SELECTOR, ".global-navigation-topbar-drawer-service-list-element-h5-text") .click()
    time.sleep(1)
    driver.find_element(By.CSS_SELECTOR, ".iam-checkbox-container").click()
    time.sleep(1)
    driver.find_element(By.CSS_SELECTOR, "#id-button-0").click()
    time.sleep(1)

    nombreVia = driver.find_element(By.XPATH, "/html/body/app-root/div/div[2]/app-administrador/app-filter/div/div/div/app-general-file-data/div/es-iam-accordion-container/section/div[1]/div/div/form/div/div[2]/es-iam-autocomplete/div/label/input")
    numDesde = driver.find_element(By.XPATH, "/html/body/app-root/div/div[2]/app-administrador/app-filter/div/div/div/app-general-file-data/div/es-iam-accordion-container/section/div[1]/div/div/form/div/div[3]/es-iam-input-text/label/input")
    numHasta = driver.find_element(By.XPATH, "/html/body/app-root/div/div[2]/app-administrador/app-filter/div/div/div/app-general-file-data/div/es-iam-accordion-container/section/div[1]/div/div/form/div/div[4]/es-iam-input-text/label/input")

    nombreVia.send_keys(calle)
    time.sleep(1)
    nombreVia.send_keys(Keys.ARROW_DOWN)
    time.sleep(1)
    nombreVia.send_keys(Keys.ENTER)
    time.sleep(1)
    numDesde.send_keys(numero)
    time.sleep(1)
    numHasta.send_keys(numero)
    time.sleep(1)
    driver.find_element(By.XPATH, "/html/body/app-root/div/div[2]/app-administrador/app-filter/div/div/div/app-general-file-data/div/div[1]/es-iam-button[1]/button").click()
    time.sleep(1)
    try:
        driver.find_element(By.XPATH, "/html/body/app-root/div/div[2]/app-administrador/app-filter/div/div/div/app-general-file-data/div/es-iam-accordion-container/section/div[4]/div/div/div/es-iam-table/div/div/span/es-iam-pagination/div/div[2]/div/div/button").click()
        time.sleep(1)
        driver.find_element(By.XPATH, "/html/body/app-root/div/div[2]/app-administrador/app-filter/div/div/div/app-general-file-data/div/es-iam-accordion-container/section/div[4]/div/div/div/es-iam-table/div/div/span/es-iam-pagination/div/div[2]/div/div/div/div[3]/button").click()
        time.sleep(1)
        

    except:
        print("O no se han encontrau resultados o algo ha ido mal")

    page = driver.page_source
    soup = BeautifulSoup(page, 'html.parser')
    declResponsable = soup.find(string=re.compile("Declaración responsable"))
        
    driver.save_screenshot("/home/gatoburrito/proyectos/" + calle + "_" + numero + "_1.png")
    time.sleep(1)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(1)    
    driver.save_screenshot("/home/gatoburrito/proyectos/" + calle + "_" + numero + "_2.png")
    time.sleep(1)
    driver.quit()
    

auto_check("MARQUES DE LEIS", "8")