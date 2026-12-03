from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


class ProductsPage(BasePage):

    PRODUCTS = (By.CSS_SELECTOR, ".inventory_item")
    PRODUCT_NAME = (By.CSS_SELECTOR, ".inventory_item_name")
    ADD_TO_CART = (By.CSS_SELECTOR, "button")
    REMOVE_BUTTON = (By.CSS_SELECTOR, ".btn.btn_primary.btn_small.btn_inventory ")
    CART = (By.CSS_SELECTOR, ".shopping_cart_link")
    CART_COUNT = (By.CSS_SELECTOR, ".shopping_cart_badge")


    def add_to_cart(self, product_name):
        products = self.driver.find_elements(*self.PRODUCTS)
        for product in products:
            name = product.find_element(*self.PRODUCT_NAME).text
            if name == product_name:
                button = product.find_element(*self.ADD_TO_CART)
                button.click()
                return self
        raise ValueError (f'Товар "{product_name}" не найден на странице')


    def remove_button(self, product_name):
        products = self.driver.find_elements(*self.PRODUCTS)
        for product in products:
            name = product.find_element(*self.PRODUCT_NAME).text
            if name == product_name:
                return product.find_element(*self.ADD_TO_CART).text
        raise ValueError(f'Товар "{product_name}" не найден на странице')


    def count_products(self, count_cart):
        add_cart_buttons = self.driver.find_elements(*self.REMOVE_BUTTON)
        for button in add_cart_buttons[:count_cart]:
            remove_button = button.text
            if remove_button == 'Add to cart':
                button.click()
        return self.get_text(self.CART_COUNT)
        raise ValueError (f'Товар "{product_name}" не найден на странице')


    def cart_list(self):
        self.click(self.CART)
        return CartPage(self.driver)
