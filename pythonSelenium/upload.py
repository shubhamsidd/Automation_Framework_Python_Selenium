from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

class upload:
    def upload1(self):
        baseurl = "https://rahulshettyacademy.com/upload-download-test/index.html"
        driver = webdriver.Chrome()
        driver.get(baseurl)
        driver.implicitly_wait(5)
        driver.maximize_window()
        file_path = r"C:\Users\DELL\OneDrive\Desktop\Applying resume\Book1.xlsx"

        file_input = driver.find_element(By.CSS_SELECTOR,".upload")
        file_input.send_keys(file_path)

ff = upload()
ff.upload1()

