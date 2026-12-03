from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC
from pages.checkout_page import CheckoutPage


class CartPage(BasePage):
    CART_PRODUCTS = (By.CSS_SELECTOR, ".cart_item")
    PRODUCT_NAME = (By.CSS_SELECTOR, ".inventory_item_name")
    PRODUCT_PRICE = (By.CSS_SELECTOR, ".inventory_item_price")
    CHECKOUT = (By.CSS_SELECTOR, "#checkout")

    def wait_until_opened(self):
        self.wait.until(EC.url_contains("cart.html"))
        return self

    def get_products(self):
        products = self.driver.find_elements(*self.CART_PRODUCTS)
        products_list = []
        for product in products:
            name = product.find_element(*self.PRODUCT_NAME).text
            products_list.append(name)
        return products_list


    def get_price(self, product_name):
        products = self.driver.find_elements(*self.CART_PRODUCTS)
        for product in products:
            name = product.find_element(*self.PRODUCT_NAME).text
            if product_name == name:
                return product.find_element(*self.PRODUCT_PRICE).text
        raise ValueError(f'Товара - {product_name} нет в корзине')

    def open_checkout(self):
        self.click(self.CHECKOUT)
        return CheckoutPage(self.driver)