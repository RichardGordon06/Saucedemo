import allure
import pytest
from pages.login_page import LoginPage



@allure.title('Негативные тесты авторизации Saucedemo')
@allure.severity(allure.severity_level.MINOR)
@pytest.mark.parametrize("username, password", [
    ('', 'secret_sauce'),
    ('standard_user', ''),
    ('test', 'test')
])
def test_authorization_negative(browser, username, password):
    login_error = 'Epic sadface: Username is required'
    password_error = 'Epic sadface: Password is required'
    all_error = 'Epic sadface: Username and password do not match any user in this service'
    errors = [login_error, password_error, all_error]

    login_page = LoginPage(browser)

    error_text = (
        login_page
        .open()
        .negative_login(username, password)
    )

    with allure.step('Проверка получения ошибки, в негативных сценариях'):
        assert error_text in errors, f'Ошибка {error_text} отсутствует в массиве {errors}'


@allure.title('Позитивный тест авторизации Saucedemo')
@allure.severity(allure.severity_level.MINOR)
def test_authorization_positive(browser):

    login_page = LoginPage(browser)

    url = (
        login_page
        .open()
        .login('standard_user', 'secret_sauce')
        .url('inventory.html')
    )

    with allure.step(f'Проверка успешного перехода на страницу с url = {url}'):
        assert url, f'Неуспешная авторизация, проверьте {url}'
