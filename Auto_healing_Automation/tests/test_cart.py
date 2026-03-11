from core.driver_manager import get_driver
from config.config import BASE_URL, USERNAME, PASSWORD
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_add_to_cart():

    driver = get_driver()

    driver.get(BASE_URL)

    login = LoginPage(driver)

    login.login(USERNAME, PASSWORD)

    inventory = InventoryPage(driver)

    inventory.add_first_product_to_cart()

    assert "inventory" in driver.current_url

    driver.quit()