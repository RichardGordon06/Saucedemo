import allure
import pytest
from pages.login_page import LoginPage



@allure.title('Тестирование кнопки "Remove" на странице товаров')
@allure.severity(allure.severity_level.MINOR)
def test_remove_button(browser):
    product_name = 'Sauce Labs Backpack'

    login_page = LoginPage(browser)

    product_page = (
        login_page
        .open()
        .login('standard_user', 'secret_sauce')
        .add_to_cart(product_name)
        .remove_button(product_name)
    )


    with allure.step('Проверка названия кнопки удаления товара, после добавления его в корзину'):
        assert product_page == "Remove", f'Название кнопки {product_page} не соответствует "Remove"'


@allure.title('Тестирование соответствия счётчика товаров в корзине, количеству выбранных товаров')
@allure.severity(allure.severity_level.MINOR)
@pytest.mark.parametrize("count_cart", [1, 2, 3, 4, 5, 6])
def test_cart_check(browser, count_cart):

    login_page = LoginPage(browser)

    product_page = (
        login_page
        .open()
        .login('standard_user', 'secret_sauce')
        .count_products(count_cart)
    )


    with allure.step(f'Проверка соответствия количества выбранных товаров {product_page} и счётчика корзины {count_cart}'):
        assert int(product_page) == count_cart, f'Количество выбранных товаров {product_page} != {count_cart} счётчику корзину'