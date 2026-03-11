from core.driver_manager import get_driver
from config.config import BASE_URL, USERNAME, PASSWORD
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_products_displayed():

    driver = get_driver()

    driver.get(BASE_URL)

    login = LoginPage(driver)

    login.login(USERNAME, PASSWORD)

    inventory = InventoryPage(driver)

    products = inventory.get_products()

    assert len(products) > 0

    driver.quit()