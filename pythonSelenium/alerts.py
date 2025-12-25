from selenium import webdriver

#chrome driver
from selenium.webdriver.chrome.service import Service
#-- Chrome
from selenium.webdriver.common.by import By
name = "Rahul"
# service_obj = Service("/Users/rahulshetty/documents/chromedriver")
# driver = webdriver.Chrome(service=service_obj)

class Alert:
    def alert(self):
        baseurl = "https://rahulshettyacademy.com/AutomationPractice/"
        driver = webdriver.Firefox()
        driver.maximize_window()
        driver.implicitly_wait(3)
        driver.get(baseurl)

        driver.find_element(By.CSS_SELECTOR, "#name").send_keys(name)
        driver.find_element(By.ID, "alertbtn").click()
        alert = driver.switch_to.alert
        alertText = alert.text
        print(alertText)
        assert name in alertText
        alert.accept()
        driver.close()


ff = Alert()
ff.alert()

#alert.dismiss()





