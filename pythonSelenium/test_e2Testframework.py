#chrome driver
import os
import sys
import json

import pytest

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from selenium import webdriver

#-- Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pageObjects.login import Loginpage
from pageObjects.ShopPage import ShopPage

test_data_path = './Data/test_e2eTestFramework.json'
with open(test_data_path) as f:
    test_data = json.load(f)
    test_list = test_data["data"]
@pytest.mark.smoke
@pytest.mark.parametrize("test_list_item",test_list)
def test_e2test(browserInstance, test_list_item):
    driver = browserInstance
    loginpage = Loginpage(driver)
    print(loginpage.getTitle())
    shop_page = loginpage.login(test_list_item["userEmail"],test_list_item["userPassword"])
    shop_page.add_product_to_cart(test_list_item["productName"])
    print(shop_page.getTitle())
    # shop_page.goTo_Cart()
    checkout_confirmation = shop_page.goTo_Cart()
    checkout_confirmation.checkout()
    checkout_confirmation.enter_delivery_address("ind")
    checkout_confirmation.validate_order()
