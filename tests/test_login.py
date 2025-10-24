from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_login(driver):
    login = LoginPage(driver)
    inventory = InventoryPage(driver)

    # 1) Open login page
    login.load()

    # 2) Login with valid user
    login.login("standard_user","secret_sauce")

    # 3) Verify inventory page loaded
    assert inventory.is_loaded()," Inventory page did not load after login"