from selenium.webdriver.common.by import By
from .base_page import BasePage

class InventoryPage(BasePage):
    TITLE = (By.CLASS_NAME,"title") # -> Product
    CART = (By.CLASS_NAME,"shopping_cart_link") # -> Icon cart
    FIRST_ADD_BTN = (By.CSS_SELECTOR,".inventory_item button") # Add to cart button
    

    def is_loaded(self) -> bool:    # เช็กว่า element ชื่อ TITLE ปรากฏบนหน้าหรือยัง
        return self.is_visible(self.TITLE)
    
    def add_first_product(self):    # คลิกปุ่ม “Add to cart” ของสินค้าชิ้นแรก
        self.click(self.FIRST_ADD_BTN)

    def add_more_product(self,count=3):
        button_add_products = self.driver.find_elements(By.CSS_SELECTOR, ".inventory_item button")
        for button in button_add_products[:count]:
            button.click() 

    def open_cart(self): # คลิก “ไอคอนรถเข็น” เพื่อเข้าไปดูสินค้าที่เราเพิ่มไว้ในตะกร้า
        self.click(self.CART)
        

    

    
