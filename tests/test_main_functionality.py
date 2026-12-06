import allure
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from urls import URL


class TestMainFunctionality:

    @allure.title('Переход по клику на Конструктор')
    def test_transition_to_constructor_by_constructor_button_successful(self, driver):
        order_feed_page = OrderFeedPage(driver)
        main_page = MainPage(driver)

        order_feed_page.open_order_feed_page()
        main_page.go_to_constructor()

        actual_url = main_page.get_current_url()

        assert actual_url == URL.MAIN_URL
        assert main_page.wait_for_constructor_title_visibility()

    @allure.title('Переход по клику на Лента заказов')
    def test_transition_to_order_feed_page_by_button_successful(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()

        order_feed_page = main_page.go_to_order_feed()

        actual_url = order_feed_page.get_current_url()

        assert actual_url == URL.ORDER_FEED
        assert order_feed_page.wait_for_order_feed_title_visibility()

    @allure.title('Открытие модального окна с деталями ингредиента')
    def test_open_ingredient_details_popup_sucessful(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()

        main_page.open_ingredient_details()

        actual_url = main_page.get_current_url()

        assert URL.INGREDIENT_MODAL_WINDOW in actual_url
        assert main_page.wait_for_ingredient_popup_visibility()
        assert main_page.wait_for_ingredient_title_visibility()

    @allure.title('Закрытие всплывающего окна по клику на крестик')
    def test_close_ingredient_details_successful(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.open_ingredient_details()

        main_page.close_ingredient_details()

        assert main_page.wait_for_ingredient_popup_invisibility()
        assert main_page.wait_for_constructor_title_visibility()

    @allure.title('Увеличение счётчика при добавлении ингредиента в заказ')
    def test_ingredient_counter_increases_after_adding_ingredient(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        initial_quantity = main_page.get_bun_counter()
    
        main_page.add_bun_to_constructor()
        main_page.wait_for_added_bun_visibility()

        final_quantity = main_page.get_bun_counter()

        assert final_quantity == initial_quantity + 2