from selenium.webdriver.common.by import By
from models.checkout_info import CheckoutInfo
from pages.base_page import BasePage


class CheckoutPage(BasePage):

    FIRST_NAME = (By.CSS_SELECTOR, "#first-name")
    LAST_NAME = (By.CSS_SELECTOR, "#last-name")
    ZIP_CODE = (By.CSS_SELECTOR, "#postal-code")
    BUTTON = (By.CSS_SELECTOR, "#continue")
    ERROR = (By.CSS_SELECTOR, ".error-message-container.error h3")

    def fill_form(self, checkout_info: CheckoutInfo):
        self.input(self.FIRST_NAME, checkout_info.first_name)
        self.input(self.LAST_NAME, checkout_info.last_name)
        self.input(self.ZIP_CODE, checkout_info.zip_code)
        self.click(self.BUTTON)
        return self.get_text(self.ERROR)
