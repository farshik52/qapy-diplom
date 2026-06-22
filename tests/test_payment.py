import allure
from pages.main_page import MainPage
from utils.db_helper import clear_db, get_payment_status, get_credit_status

@allure.feature("Покупка тура")
@allure.story("Оплата дебетовой картой")
class TestDebitPayment:

    @allure.title("Успешная оплата картой APPROVED")
    def test_successful_payment_approved_card(self, driver):
        with allure.step("Очистка базы данных"):
            clear_db()
        page = MainPage(driver)
        with allure.step("Открываем главную страницу"):
            page.open()
        with allure.step("Выбираем обычную покупку"):
            page.select_buy_debit()
        with allure.step("Заполняем форму валидными данными"):
            page.fill_form(card="4444 4444 4444 4441", month="12", year="27", owner="IVAN IVANOV", cvc="123")
            page.submit()
        with allure.step("Проверяем появление успешного уведомления в UI"):
            assert page.wait_for_success_message() == True, "Уведомление об успехе не появилось"
        with allure.step("Проверяем, что НЕТ уведомления об ошибке"):
            assert page.is_error_message_visible() == False, "БАГ: Появилось уведомление об ошибке при валидной карте!"

    @allure.title("Отказ в оплате картой DECLINED")
    def test_declined_payment_card(self, driver):
        with allure.step("Очистка базы данных"):
            clear_db()
        page = MainPage(driver)
        with allure.step("Открываем главную страницу"):
            page.open()
        with allure.step("Выбираем обычную покупку"):
            page.select_buy_debit()
        with allure.step("Заполняем форму картой DECLINED"):
            page.fill_form(card="4444 4444 4444 4442", month="12", year="28", owner="ALEKSEY", cvc="123")
            page.submit()
        with allure.step("Проверяем появление уведомления об ошибке в UI"):
            assert page.is_error_message_visible() == True, "Уведомление об ошибке не появилось, хотя карта DECLINED"
        with allure.step("Проверяем запись в БД"):
            db_status = get_payment_status()
            assert db_status == "DECLINED", f"Ожидаемый статус DECLINED, но в БД записано {db_status}"


@allure.feature("Покупка тура")
@allure.story("Покупка в кредит по данным карты")
class TestCreditPayment:

    @allure.title("Успешный кредит по карте APPROVED")
    def test_successful_credit_approved_card(self, driver):
        with allure.step("Очистка базы данных"):
            clear_db()
        page = MainPage(driver)
        with allure.step("Открываем главную страницу"):
            page.open()
        with allure.step("Выбираем покупку в кредит"):
            page.select_buy_credit()
        with allure.step("Заполняем форму валидными данными"):
            page.fill_form(card="4444 4444 4444 4441", month="12", year="28", owner="ALEKSEY", cvc="123")
            page.submit()
        with allure.step("Проверяем появление успешного уведомления в UI"):
            assert page.wait_for_success_message() == True, "Уведомление об успехе не появилось"
        with allure.step("Проверяем, что НЕТ уведомления об ошибке"):
            assert page.is_error_message_visible() == False, "БАГ: Появилось уведомление об ошибке!"
        with allure.step("Проверяем запись в БД (Кредитная таблица)"):
            db_status = get_credit_status()
            assert db_status == "APPROVED", f"Ожидаемый статус APPROVED, но в БД записано {db_status}"

    @allure.title("Отказ в кредите по карте DECLINED")
    def test_declined_credit_card(self, driver):
        with allure.step("Очистка базы данных"):
            clear_db()
        page = MainPage(driver)
        with allure.step("Открываем главную страницу"):
            page.open()
        with allure.step("Выбираем покупку в кредит"):
            page.select_buy_credit()
        with allure.step("Заполняем форму картой DECLINED"):
            page.fill_form(card="4444 4444 4444 4442", month="12", year="28", owner="ALEKSEY", cvc="123")
            page.submit()
        with allure.step("Проверяем появление уведомления об ошибке в UI"):
            assert page.is_error_message_visible() == True, "Уведомление об ошибке не появилось"
        with allure.step("Проверяем запись в БД (Кредитная таблица)"):
            db_status = get_credit_status()
            assert db_status == "DECLINED", f"Ожидаемый статус DECLINED, но в БД записано {db_status}"


@allure.feature("Покупка тура")
@allure.story("Валидация полей формы")
class TestValidation:

    @allure.title("Отправка пустой формы (Дебетовая карта)")
    def test_empty_form_debit(self, driver):
        page = MainPage(driver)
        with allure.step("Открываем главную страницу"):
            page.open()
        with allure.step("Выбираем обычную покупку"):
            page.select_buy_debit()
        with allure.step("Оставляем поля пустыми и нажимаем Продолжить"):
            page.submit()
        with allure.step("Проверяем появление ошибок валидации под полями"):
            assert page.is_validation_error_visible() == True, "Форма отправилась пустой, ошибки валидации не появились!"
            
    @allure.title("Невалидный номер карты (короткий)")
    def test_invalid_card_number(self, driver):
        page = MainPage(driver)
        with allure.step("Открываем главную страницу"):
            page.open()
        with allure.step("Выбираем обычную покупку"):
            page.select_buy_debit()
        with allure.step("Вводим короткий номер карты и валидные остальные данные"):
            page.fill_form(card="4444", month="12", year="28", owner="ALEKSEY", cvc="123")
            page.submit()
        with allure.step("Проверяем появление ошибок валидации"):
            assert page.is_validation_error_visible() == True, "Форма пропустила короткий номер карты!"

    @allure.title("Невалидный месяц (больше 12)")
    def test_invalid_month(self, driver):
        page = MainPage(driver)
        with allure.step("Открываем главную страницу"):
            page.open()
        with allure.step("Выбираем обычную покупку"):
            page.select_buy_debit()
        with allure.step("Вводим 13-й месяц"):
            page.fill_form(card="4444 4444 4444 4441", month="13", year="28", owner="ALEKSEY", cvc="123")
            page.submit()
        with allure.step("Проверяем появление ошибок валидации"):
            assert page.is_validation_error_visible() == True, "Форма приняла 13-й месяц!"

    @allure.title("Невалидный CVC (меньше 3 цифр)")
    def test_invalid_cvc(self, driver):
        page = MainPage(driver)
        with allure.step("Открываем главную страницу"):
            page.open()
        with allure.step("Выбираем обычную покупку"):
            page.select_buy_debit()
        with allure.step("Вводим CVC из одной цифры"):
            page.fill_form(card="4444 4444 4444 4441", month="12", year="28", owner="ALEKSEY", cvc="1")
            page.submit()
        with allure.step("Проверяем появление ошибок валидации"):
            assert page.is_validation_error_visible() == True, "Форма приняла короткий CVC!"