from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.product_page import ProductsPage


class LoginPage(BasePage):
    USERNAME = (By.CSS_SELECTOR, "#user-name")
    PASSWORD = (By.CSS_SELECTOR, "#password")
    ENTER_BUTTON = (By.CSS_SELECTOR, "#login-button")
    ERROR = (By.CSS_SELECTOR, ".error-message-container.error")

    def open(self):
        self.driver.get("https://www.saucedemo.com/")
        return self

    def login(self, username, password):
        self.input(self.USERNAME, username)
        self.input(self.PASSWORD, password)
        self.click(self.ENTER_BUTTON)
        return ProductsPage(self.driver)


    def negative_login(self, username, password):
        self.input(self.USERNAME, username)
        self.input(self.PASSWORD, password)
        self.click(self.ENTER_BUTTON)
        return self.get_text(self.ERROR)