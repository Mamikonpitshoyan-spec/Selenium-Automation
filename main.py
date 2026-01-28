from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()
try:
    driver.get(url='https://smartcode.am/hy/')
    time.sleep(3)
    driver.find_element(By.CSS_SELECTOR, 'body > main > header > div > div > div > a.but-main').click()
    time.sleep(3)
    driver.find_element(By.CSS_SELECTOR, 'body > div.overlay > div > div.overlay-body > form > p:nth-child(2) > select > option:nth-child(19)').click()
    time.sleep(3)
    driver.find_element(By.CSS_SELECTOR, 'body > div.overlay > div > div.overlay-body > form > p:nth-child(3) > input[type=text]').send_keys('Mamikon Pitshoyan')
    time.sleep(3)
    driver.find_element(By.CSS_SELECTOR, 'body > div.overlay > div > div.overlay-body > form > p:nth-child(4) > input[type=mail]').send_keys('mamikonpitshoyan@gmail.com')
    time.sleep(3)
    driver.find_element(By.CSS_SELECTOR, 'body > div.overlay > div > div.overlay-body > form > p:nth-child(5) > input[type=tel]').send_keys('+374 44 10 10 10')
    time.sleep(3)
    driver.find_element(By.CSS_SELECTOR, 'body > div.overlay > div > div.overlay-body > form > p:nth-child(6) > select > option:nth-child(4)').click()
    time.sleep(3)
except Exception as ex:
    print(ex.__class__.__name__)
finally:
    driver.close()
    driver.quit()




