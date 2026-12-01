from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_add_item_to_cart(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    assert inventory_page.get_page_title() == "Products"

    inventory_page.add_backpack_to_cart()
    assert inventory_page.get_cart_count() == "1"