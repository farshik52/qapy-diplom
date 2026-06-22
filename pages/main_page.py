from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class MainPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "http://localhost:8080"
        
        # Локаторы (возможно, придется корректировать под реальную верстку приложения)
        self.buy_button = (By.XPATH, "//span[text()='Купить']")
        self.btn_buy_credit = (By.XPATH, "//span[text()='Купить в кредит']")
        
        # Инпуты по плейсхолдерам или соседним текстам
        self.card_number_input = (By.CSS_SELECTOR, "input[placeholder='0000 0000 0000 0000']")
        self.month_input = (By.CSS_SELECTOR, "input[placeholder='08']")
        self.year_input = (By.CSS_SELECTOR, "input[placeholder='22']")
        
        # Для поля "Владелец" и "CVC" может не быть плейсхолдеров, ищем по структуре
        self.owner_input = (By.XPATH, "//span[text()='Владелец']/..//input")
        self.cvc_input = (By.CSS_SELECTOR, "input[placeholder='999']")
        
        self.continue_button = (By.XPATH, "//span[text()='Продолжить']")
        self.success_msg = (By.XPATH, "//*[contains(text(), 'Операция одобрена Банком')]")
        self.error_msg = (By.XPATH, "//*[contains(text(), 'Банк отказал')]")

    def open(self):
        self.driver.get(self.url)

    def select_buy_debit(self):
        self.driver.find_element(*self.buy_button).click()

    def select_buy_credit(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.btn_buy_credit)).click()

    def fill_form(self, card, month, year, owner, cvc):
        self.driver.find_element(*self.card_number_input).send_keys(card)
        self.driver.find_element(*self.month_input).send_keys(month)
        self.driver.find_element(*self.year_input).send_keys(year)
        self.driver.find_element(*self.owner_input).send_keys(owner)
        self.driver.find_element(*self.cvc_input).send_keys(cvc)

    def submit(self):
        self.driver.find_element(*self.continue_button).click()

    def wait_for_success_message(self):
        element = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(self.success_msg)
        )
        return True

    def is_error_message_visible(self):
        try:
            # Увеличили время до 15 секунд, чтобы симулятор успел ответить
            WebDriverWait(self.driver, 15).until(EC.visibility_of_element_located(self.error_msg))
            return True
        except TimeoutException:
            return False

    def is_validation_error_visible(self):
        try:
            # Ищем хотя бы одно красное предупреждение под полем ввода
            WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, ".input__sub"))
            )
            return True
        except TimeoutException:
            return False