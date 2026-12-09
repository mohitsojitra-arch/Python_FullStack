from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://darshanums.in/Login.aspx")

text_box = driver.find_element(By.NAME, "my-text")
text_box2 = driver.find_element(By.NAME, "my-password")
text_box3 = driver.find_element(By.NAME, "my-textarea")


text_box.send_keys("Mohit Sojitra")
time.sleep(5)

text_box2.send_keys("Mohit@123")
time.sleep(5)

text_box3.send_keys("Vadiya")

time.sleep(10)

submit_button = driver.find_element(By.CSS_SELECTOR, "button")
submit_button.click()

driver.quit()