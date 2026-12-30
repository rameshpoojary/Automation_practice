# 1) Count number of rows & columns
# 2) Read specific row & Column data
# 3) Read all the rows & Columns data
# 4) Read data based on condition (List books name whose author is Mukesh)
from time import sleep
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

serv_obj = Service(r"C:\Users\rames\driver\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=serv_obj)

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()  # maximize window
sleep(3)
# 1) Count number of rows & columns
noOfRows= len(driver.find_elements(By.XPATH,"//table[@name='BookTable']//tr"))
noOfColumn= len(driver.find_elements(By.XPATH, "//table[@name='BookTable']//tr[1]/th"))
print("Number of rows ",noOfRows)
print("Number of columns ", noOfColumn)

# 2) Read specific row & Column data
data= driver.find_element(By.XPATH,"//table[@name='BookTable']//tr[5]/td[1]").text
print(data)

# 3) Read all the rows & Columns data
# print("printing all the rows and columns.................")

# for r in range(2, noOfRows+1):
#     for c in range(1, noOfColumn+1):
#         data= driver.find_element(By.XPATH, "//table[@name='BookTable']/tbody/tr["+str(r)+"]/td["+str(c)+"]").text
#         print(data,end='  ')
#     print()

# 4) Read data based on condition (List books name whose author is Mukesh)
for r in range(2, noOfRows+1):
    authorname = driver.find_element(By.XPATH, "//table[@name='BookTable']/tbody/tr[" + str(r) + "]/td[2]").text
    if authorname=="Mukesh":
        bookname = driver.find_element(By.XPATH, "//table[@name='BookTable']/tbody/tr[" + str(r) + "]/td[1]").text
        price = driver.find_element(By.XPATH, "//table[@name='BookTable']/tbody/tr[" + str(r) + "]/td[4]").text
        print(bookname, "   ", authorname,"   ", price)

driver.close()