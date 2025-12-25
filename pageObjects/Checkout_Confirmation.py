from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from utils.browserutils import BrowserUtils


class Checkout_Confirmation(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.checkout_button = (By.XPATH, "//button[@class='btn btn-success']")
        self.country_input = (By.XPATH, "//input[@id='country']")
        self.country_option = (By.LINK_TEXT, "India")
        self.checkboxb = (By.XPATH, "//div[@class='checkbox checkbox-primary']")
        self.submit_button = (By.CSS_SELECTOR, "input[type='submit']")
        self.sucess_message = (By.CLASS_NAME, "alert-success")

    def checkout(self):
        self.driver.find_element(*self.checkout_button).click()


    def enter_delivery_address(self, CountryName):
        self.driver.find_element(*self.country_input).send_keys(CountryName)
        wait = WebDriverWait(self.driver, 10)
        wait.until(expected_conditions.presence_of_element_located((self.country_option)))
        self.driver.find_element(*self.country_option).click()
        self.driver.find_element(*self.checkboxb).click()
        self.driver.find_element(*self.submit_button).click()



    def validate_order(self):
        success_text = self.driver.find_element(*self.sucess_message).text
        assert "Success! Thank you!" in success_text
