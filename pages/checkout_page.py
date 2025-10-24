from selenium.webdriver.common.by import By
from .base_page import BasePage
from .inventory_page import InventoryPage
from .login_page import LoginPage

class CheckoutPage(BasePage):
    TITLE = (By.CSS_SELECTOR,".title") # -> Your Cart
    CHECKOU_BTN = (By.CSS_SELECTOR,"#checkout") # -> Checkout button 
    FIRST_NAME = (By.ID,"first-name")
    LAST_NAME = (By.ID,"last-name")
    ZIP_CODE = (By.ID,"postal-code")
    CONTINUE_BTN = (By.CSS_SELECTOR,"#continue")
    FINISH_BTN = (By.CSS_SELECTOR,"#finish")
    CHECKOUT_COMPLTET =(By.CSS_SELECTOR,".title")

    def is_load_page(self) -> bool:
        return self.is_visible(self.TITLE)
    
    def checkout_cilck(self):
        self.click(self.CHECKOU_BTN)

    def input_information_user(self,firstname:str,lastname:str,zipcode:str):
        self.type(self.FIRST_NAME,firstname)
        self.type(self.LAST_NAME,lastname)
        self.type(self.ZIP_CODE,zipcode)
        self.click(self.CONTINUE_BTN)
    
    def finish_click(self):
        self.click(self.FINISH_BTN)
        
    def checkout_complete_page(self) -> bool:    # เช็กว่า element ชื่อ TITLE ปรากฏบนหน้าหรือยัง
        return self.is_visible(self.CHECKOUT_COMPLTET)



