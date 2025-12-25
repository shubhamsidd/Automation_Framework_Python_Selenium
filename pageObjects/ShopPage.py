from selenium.webdriver.common.by import By

from pageObjects.Checkout_Confirmation import Checkout_Confirmation
from utils.browserutils import BrowserUtils


class ShopPage(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.shop_link = (By.CSS_SELECTOR, "a[href$='/angularpractice/shop']")
        self.product_cards = (By.XPATH, "//div[@class='card h-100']")
        self.proceed_to_checkout_button = (By.CSS_SELECTOR, "a[class*='nav-link btn btn-primary']")


    def add_product_to_cart(self, product_name):
        #  //a[contains(@href,'shop')]    a[href*='shop']
        self.driver.find_element(*self.shop_link).click()
        products = self.driver.find_elements(*self.product_cards)

        for product in products:
            productName = product.find_element(By.XPATH, "div/h4/a").text
            if productName == product_name:
                product.find_element(By.XPATH, "div/button").click()

    def goTo_Cart(self):
        self.driver.find_element(*self.proceed_to_checkout_button).click()
        checkout_confirmation = Checkout_Confirmation(self.driver)
        return checkout_confirmation

