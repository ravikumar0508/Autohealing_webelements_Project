from selenium.webdriver.common.by import By

class InventoryPage:

    products = (By.CLASS_NAME, "inventory_item")
    add_to_cart_buttons = (By.XPATH, "//button[contains(text(),'Add to cart')]")

    def __init__(self, driver):

        self.driver = driver

    def get_products(self):

        return self.driver.find_elements(*self.products)

    def add_first_product_to_cart(self):

        buttons = self.driver.find_elements(*self.add_to_cart_buttons)

        buttons[0].click()