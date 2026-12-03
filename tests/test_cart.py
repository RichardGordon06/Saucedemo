import allure
import pytest
from pages.login_page import LoginPage


@allure.title('Тестирование корзины товаров Saucedemo')
@allure.severity(allure.severity_level.MINOR)
@pytest.mark.parametrize("product_name, product_price", [
    ('Sauce Labs Backpack', '$29.99'),
    ('Sauce Labs Bike Light', '$9.99'),
    ('Sauce Labs Bolt T-Shirt', '$15.99'),
    ('Sauce Labs Fleece Jacket', '$49.99'),
    ('Sauce Labs Onesie', '$7.99'),
    ('Test.allTheThings() T-Shirt (Red)', '$15.99')

])
def test_cart(browser, product_name, product_price):

    login_page = LoginPage(browser)

    cart_page = (
        login_page
        .open()
        .login('standard_user', 'secret_sauce')
        .add_to_cart(product_name)
        .cart_list()
        .wait_until_opened()
    )

    products = cart_page.get_products()


    with allure.step('Проверка названия товара, на странице товаров и в корзине'):
        assert product_name in products, f'Название выбранного товара {product_name}, не совпадает с товаром {products} находящимся в корзине'
    with allure.step('Проверка цены товара, на странице товаров и в корзине'):
        assert cart_page.get_price(product_name) == product_price, f'Цена {product_price} не совпадает с ценой {cart_page.get_price(product_name)} в корзине'
