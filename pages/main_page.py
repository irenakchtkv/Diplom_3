import allure
from urls import URL
from pages.base_page import BasePage
from pages.order_feed_page import OrderFeedPage
from locators.main_page_locators import MainPageLocators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC




class MainPage(BasePage):

    @allure.step('Открыть главную страницу Stellar Burgers')
    def open_main_page(self):
        self.open_page(URL.MAIN_URL)

    @allure.step('Проверить URL главной страницы')
    def check_main_page_url(self):
        return self.wait_for_url(URL.MAIN_URL)

    @allure.step('Нажать на кнопку Конструктор')
    def click_constructor_button(self):
        self.click_on_element(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Нажать на кнопку Лента Заказов')
    def click_order_feed_button(self):
        self.click_on_element(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step('Видимость заголовка Соберите бургер')
    def wait_for_constructor_title_visibility(self):
        return self.wait_for_element_visibility(MainPageLocators.BURGER_ASSEMBLE_TITLE)

    @allure.step('Нажать на карточку булочки')
    def click_on_bun(self):
        self.click_on_element(MainPageLocators.CHOSEN_BUN)

    @allure.step('Дождаться появления модального окна с деталями об ингредиенте')
    def wait_for_ingredient_popup_visibility(self):
        return self.wait_for_element_visibility(MainPageLocators.INGREDIENT_DETAILS_POPUP)

    @allure.step('Дождаться появления заголовка модального окна об ингредиенте')
    def wait_for_ingredient_title_visibility(self):
        return self.wait_for_element_visibility(MainPageLocators.INGREDIENT_DETAILS_TITLE)
    
    @allure.step('Проверить URL страницы при открытии модального окна об ингредиенте')
    def check_ingredient_url(self):
        return self.wait_for_url_contains(URL.INGREDIENT_MODAL_WINDOW)

    @allure.step('Закрыть модальное окно')
    def close_modal_window(self):
        self.click_on_element(MainPageLocators.CLOSE_MODAL_BUTTON)

    @allure.step('Дождаться исчезновения модального окна об ингредиенте')
    def wait_for_ingredient_popup_invisibility(self):
        return self.wait_for_element_invisibility(MainPageLocators.INGREDIENT_DETAILS_POPUP)

    @allure.step('Получить значение счётчика булочки')
    def get_bun_counter(self):
        text = self.get_element_text(MainPageLocators.BUN_COUNTER)
        return int(text)

    @allure.step('Добавить булочку в конструктор')
    def add_bun_to_constructor(self):
        self.drag_and_drop_element(MainPageLocators.CHOSEN_BUN, MainPageLocators.INGREDIENT_DRAG_AREA)

    @allure.step('Добавить начинку в конструктор')
    def add_filling_to_constructor(self):
        self.drag_and_drop_element(MainPageLocators.CHOSEN_FILLING, MainPageLocators.INGREDIENT_DRAG_AREA)
    
    @allure.step('Дождаться появление добавленной булочки в конструкторе')
    def wait_for_added_bun_visibility(self):
        return self.wait_for_element_visibility(MainPageLocators.BUN_INSIDE_CONSTRUCTOR)

    @allure.step('Нажать на кнопку Оформить заказ')
    def click_make_order_button(self):
        self.click_on_element(MainPageLocators.MAKE_ORDER_BUTTON)

    @allure.step('Дождаться появления модального окна с подтверждением заказа')
    def wait_for_order_popup_visibility(self):
        return self.wait_for_element_visibility(MainPageLocators.ORDER_CONFIRM_POPUP)
    
    @allure.step('Зафиксировать номер оформленного заказа')
    def get_order_number(self, timeout=30):
        self.wait_for_element_visibility(MainPageLocators.ORDER_NUMBER)

        WebDriverWait(self.driver, timeout).until_not(
            EC.text_to_be_present_in_element(MainPageLocators.ORDER_NUMBER, "9999"))

        return self.get_element_text(MainPageLocators.ORDER_NUMBER)
    
    @allure.step('Дождаться исчезновения модального окна с подтверждением заказа')
    def wait_for_order_popup_invisibility(self):
        return self.wait_for_element_invisibility(MainPageLocators.ORDER_CONFIRM_POPUP)

# Составные методы

    @allure.step('Перейти в Конструктор')
    def go_to_constructor(self):
        self.click_constructor_button()
        self.check_main_page_url()
        return self.wait_for_constructor_title_visibility()

    @allure.step('Перейти в Ленту заказов')
    def go_to_order_feed(self):
        self.click_order_feed_button()
        order_feed_page = OrderFeedPage(self.driver)
        order_feed_page.check_order_feed_url()
        order_feed_page.wait_for_order_feed_title_visibility()
        return order_feed_page

    @allure.step('Открытие модального окна об ингредиенте')
    def open_ingredient_details(self):
        self.click_on_bun()
        self.wait_for_ingredient_popup_visibility()
        self.check_ingredient_url()
        return self.wait_for_ingredient_title_visibility()

    @allure.step('Закрытие модального окна')
    def close_ingredient_details(self):
        self.close_modal_window()
        return self.wait_for_ingredient_popup_invisibility()

    @allure.step('Собрать бургер')
    def assemble_burger(self):
        self.check_main_page_url()
        self.wait_for_constructor_title_visibility()
        self.add_bun_to_constructor()
        self.wait_for_added_bun_visibility()
        self.add_filling_to_constructor()

    @allure.step('Оформить заказ')
    def make_order(self):
        self.assemble_burger()
        self.click_make_order_button()
        self.wait_for_order_popup_visibility()
        return self.get_order_number()

    @allure.step('Закрыть окно подтверждения заказа')
    def close_order_popup(self):
        self.close_modal_window()
        return self.wait_for_order_popup_invisibility()