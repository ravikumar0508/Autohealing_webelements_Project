from core.driver_manager import get_driver
from config.config import BASE_URL, USERNAME, PASSWORD
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_checkout():

    driver = get_driver()

    driver.get(BASE_URL)

    login = LoginPage(driver)

    login.login(USERNAME, PASSWORD)

    inventory = InventoryPage(driver)

    inventory.add_first_product_to_cart()

    driver.get("https://www.saucedemo.com/cart.html")

    cart = CartPage(driver)

    cart.checkout()

    checkout = CheckoutPage(driver)

    checkout.enter_details("Ravi", "Kumar", "585101")

    assert "checkout" in driver.current_url

    driver.quit()