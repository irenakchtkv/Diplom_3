from pages.base_page import BasePage
from selenium.webdriver.support.wait import WebDriverWait
from locators.order_feed_page_locators import OrderFeedPageLocators
from urls import URL
import allure


class OrderFeedPage(BasePage):

    @allure.step('Открыть страницу Лента заказов')
    def open_order_feed_page(self):
        self.open_page(URL.ORDER_FEED)

    @allure.step('Проверить URL страницы Лента заказов')
    def check_order_feed_url(self):
        return self.wait_for_url(URL.ORDER_FEED)

    @allure.step('Видимость заголовка Лента заказов')
    def wait_for_order_feed_title_visibility(self):
        return self.wait_for_element_visibility(OrderFeedPageLocators.ORDER_FEED_TITLE)

    @allure.step('Получить значение счетчика Выполнено за всё время')
    def get_all_time_counter(self):
        text = self.get_element_text(OrderFeedPageLocators.ALL_TIME_COUNTER)
        return int(text)

    @allure.step('Получить значение счетчика Выполнено за сегодня')
    def get_today_counter(self):
        text = self.get_element_text(OrderFeedPageLocators.TODAY_COUNTER)
        return int(text)

    @allure.step('Получить список номеров заказов из раздела В работе')
    def get_in_process_order_numbers(self):
        elements = self.find_elements(OrderFeedPageLocators.IN_PROCESS_ORDERS)
        order_numbers = []

        for element in elements:
            if element.text.isdigit():
                order_numbers.append(int(element.text))

        return order_numbers

    @allure.step('Дождаться увеличения счётчика за всё время')
    def wait_for_all_time_counter_increase(self, initial_value, timeout=30):
        return WebDriverWait(self.driver, timeout).until(
            lambda _: self.get_all_time_counter() > initial_value
            )

    @allure.step('Дождаться увеличения счётчика за сегодня')
    def wait_for_today_counter_increase(self, initial_value, timeout=30):
        return WebDriverWait(self.driver, timeout).until(
            lambda _: self.get_today_counter() > initial_value
        )
    
    @allure.step('Дождаться появления конкретного номера заказа в разделе В работе')
    def wait_for_order_in_process(self, order_number, timeout=30):
        return WebDriverWait(self.driver, timeout).until(
            lambda _: int(order_number) in self.get_in_process_order_numbers()
        )