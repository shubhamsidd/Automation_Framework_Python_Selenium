import time

from selenium import webdriver

#chrome driver
from selenium.webdriver.chrome.service import Service
#-- Chrome
from selenium.webdriver.common.by import By

# service_obj = Service("/Users/rahulshetty/documents/chromedriver")
# driver = webdriver.Chrome(service=service_obj)
class Wait:
    def wait(self):
        baseurl = "https://rahulshettyacademy.com/seleniumPractise/#/"
        driver = webdriver.Chrome()
        driver.get(baseurl)
        driver.maximize_window()
        driver.implicitly_wait(5)

        # 5 seconds is max time out.. 2 seconds (3 seconds save)
        searchbox = ".search-keyword"
        searchbox_text = "ber"
        driver.find_element(By.CSS_SELECTOR,searchbox).send_keys(searchbox_text)
        time.sleep(2)

        results = driver.find_elements(By.XPATH, "//div[@class='products']/div")#list[]
        count = len(results)
        assert count > 0
        for result in results:
            result.find_element(By.XPATH,"div/button").click()

        driver.find_element(By.CSS_SELECTOR,"img[alt='Cart']").click()
        driver.find_element(By.XPATH,"//button[text()='PROCEED TO CHECKOUT']").click()

        driver.find_element(By.CSS_SELECTOR,".promoCode").send_keys("rahulshettyacademy")
        driver.find_element(By.CSS_SELECTOR,".promoBtn").click()

        print(driver.find_element(By.CLASS_NAME,"promoInfo").text)
        driver.close()

ff = Wait()
ff.wait()

















