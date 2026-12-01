import time
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage


def test_complete_e2e_checkout(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    checkout_page = CheckoutPage(driver)

    # 1. Login
    login_page.open()
    time.sleep(1.5)
    login_page.login("standard_user", "secret_sauce")
    time.sleep(1.5)

    # 2. Add product & open cart
    inventory_page.add_backpack_to_cart()
    time.sleep(1.5)
    inventory_page.go_to_cart()
    time.sleep(1.5)

    # 3. Complete checkout
    checkout_page.start_checkout()
    time.sleep(1.5)
    checkout_page.fill_shipping_info("Rahul", "Sharma", "500081")
    time.sleep(1.5)
    checkout_page.finish_order()
    time.sleep(2)

    assert checkout_page.get_confirmation_message() == "Thank you for your order!"