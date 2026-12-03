import allure
from models.checkout_info import CheckoutInfo
from pages.login_page import LoginPage


@allure.title('Тестирование страницы чекаута в Saucedemo') #Тут намеренно не использована параметризация
@allure.severity(allure.severity_level.MINOR)
def test_checkout(browser):
    errors = ['Error: First Name is required', 'Error: Last Name is required', 'Error: Postal Code is required' ]

    # Создаем Value Object с данными для формы
    user_data_1 = CheckoutInfo(
        first_name="",
        last_name="Ivanov",
        zip_code="424000"
    )
    user_data_2 = CheckoutInfo(
        first_name="Ivanov",
        last_name="",
        zip_code="424000"
    )
    user_data_3 = CheckoutInfo(
        first_name="Ivanov",
        last_name="Ivanov",
        zip_code=""
    )

    login_page = LoginPage(browser)

    error_text_1 = (
        login_page
        .open()
        .login('standard_user', 'secret_sauce')
        .add_to_cart('Sauce Labs Backpack')
        .cart_list()
        .wait_until_opened()
        .open_checkout()
        .fill_form(user_data_1)  # Передаем объект целиком
    )

    error_text_2 = (
        login_page
        .open()
        .login('standard_user', 'secret_sauce')
        .add_to_cart('Sauce Labs Backpack')
        .cart_list()
        .wait_until_opened()
        .open_checkout()
        .fill_form(user_data_2)  # Передаем объект целиком
    )

    error_text_3 = (
        login_page
        .open()
        .login('standard_user', 'secret_sauce')
        .add_to_cart('Sauce Labs Backpack')
        .cart_list()
        .wait_until_opened()
        .open_checkout()
        .fill_form(user_data_3)  # Передаем объект целиком
    )

    with allure.step('Проверка first_name чекаута'):
        assert error_text_1 in  errors, f'Неожиданный текст завершения: {error_text_1}'

    with allure.step('Проверка last_name чекаута'):
        assert error_text_2 in  errors, f'Неожиданный текст завершения: {error_text_2}'

    with allure.step('Проверка postal_code чекаута'):
        assert error_text_3 in  errors, f'Неожиданный текст завершения: {error_text_3}'
