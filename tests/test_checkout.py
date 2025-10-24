import time 
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage
from selenium.webdriver.common.by import By

def test_checkout(driver):
    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    checkout = CheckoutPage(driver)

    # Login
    login.load()
    time.sleep(2)  # Wait 2 seconds to see the page load
    login.login("standard_user","secret_sauce")
    time.sleep(2)  # Wait 2 seconds to see login complete
    assert inventory.is_loaded()

    # Inventory Page
    #inventory.add_first_product() # select 1 product
    inventory.add_more_product()
    inventory.open_cart()
    time.sleep(2)

    # Checkout Page
    checkout.is_load_page()
    checkout.checkout_cilck()
    time.sleep(2)
    checkout.input_information_user("Harry","Potter","55555")
    time.sleep(2)
    checkout.finish_click()
    time.sleep(2)
    assert checkout.checkout_complete_page(),"Checkout: Complete!"
    





    

