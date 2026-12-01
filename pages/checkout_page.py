from selenium.webdriver.common.by import By


class CheckoutPage:
    # 1. Locators
    CHECKOUT_BUTTON = (By.ID, "checkout")
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    CONFIRMATION_HEADER = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver

    # 2. Page Actions
    def start_checkout(self):
        self.driver.find_element(*self.CHECKOUT_BUTTON).click()

    def fill_shipping_info(self, first_name, last_name, postal_code):
        self.driver.find_element(*self.FIRST_NAME_INPUT).send_keys(first_name)
        self.driver.find_element(*self.LAST_NAME_INPUT).send_keys(last_name)
        self.driver.find_element(*self.POSTAL_CODE_INPUT).send_keys(postal_code)
        self.driver.find_element(*self.CONTINUE_BUTTON).click()

    def finish_order(self):
        self.driver.find_element(*self.FINISH_BUTTON).click()

    def get_confirmation_message(self):
        return self.driver.find_element(*self.CONFIRMATION_HEADER).text