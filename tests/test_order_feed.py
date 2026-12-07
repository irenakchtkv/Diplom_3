import allure
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from urls import URL


class TestOrderFeed:


    @allure.title('Увеличение счётчика "Выполнено за всё время" при создании заказа')
    def test_increasing_all_time_counter_after_ordering_successful(self, authorized_user):
        main_page = MainPage(authorized_user)

        order_page = main_page.go_to_order_feed()
        initial_count = order_page.get_all_time_counter()

        main_page.go_to_constructor()
        main_page.make_order()
        main_page.close_order_popup()
        main_page.go_to_order_feed()

        order_page.wait_for_all_time_counter_increase(initial_count)
        final_count = order_page.get_all_time_counter()

        assert final_count > initial_count
    
    @allure.title('Увеличение счётчика "Выполнено за сегодня" при создании заказа')
    def test_increasing_today_counter_after_ordering_successful(self, authorized_user):
        main_page = MainPage(authorized_user)

        order_page = main_page.go_to_order_feed()
        initial_count = order_page.get_today_counter()

        main_page.go_to_constructor()
        main_page.make_order()
        main_page.close_order_popup()
        main_page.go_to_order_feed()

        order_page.wait_for_today_counter_increase(initial_count)
        final_count = order_page.get_today_counter()

        assert final_count > initial_count

    @allure.title('После оформления заказа его номер появляется в разделе "В работе"')
    def test_order_number_in_process_section_after_ordering_successful(self, authorized_user):
        main_page = MainPage(authorized_user)

        order_number = main_page.make_order()
        main_page.close_order_popup()

        order_page = main_page.go_to_order_feed()
        order_page.wait_for_order_in_process(order_number)

        order_list = order_page.get_in_process_order_numbers()

        assert int(order_number) in order_list



