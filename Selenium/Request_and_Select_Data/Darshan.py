from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://darshanums.in/Login.aspx")


text_box=driver.find_element(By.ID,"rblRole_1")
text_box.click()

time.sleep(1)

UserName=driver.find_element(By.NAME,"txtUsername")
UserPassword=driver.find_element(By.NAME,"txtPassword")


UserName.send_keys("25030501044")

time.sleep(1)


UserPassword.send_keys("Q!W@E#23q1w2e3")

time.sleep(1)

Submit_Button=driver.find_element(By.ID,"btnLogin")
Submit_Button.click()

time.sleep(1)


Exam=driver.find_element(By.LINK_TEXT,"Exam")
Exam.click()

time.sleep(2)


Result=driver.find_element(By.LINK_TEXT,"Result")
Result.click()

time.sleep(2)

dropmenu=driver.find_element(By.CSS_SELECTOR,"span.select2-selection__rendered")
dropmenu.click()

time.sleep(2)

dropitem=driver.find_element(By.CSS_SELECTOR,"li.select2-rendered__match")
tetx1=dropitem.text
tetx1.click()


time.sleep(10)

driver.quit()



