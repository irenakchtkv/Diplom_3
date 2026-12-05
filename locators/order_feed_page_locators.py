from selenium.webdriver.common.by import By

class OrderFeedPageLocators:

    #Заголовок страницы
    ORDER_FEED_TITLE = (By.XPATH, './/h1[text()="Лента заказов"]') # Заголовок «Лента заказов»

    #Счётчики заказов
    ALL_TIME_COUNERT = (By.XPATH, './/div[p[text()="Выполнено за все время:"]]/p[2]') # Счётчик «Выполнено за всё время»
    TODAY_COUNTER = (By.XPATH, './/div[p[text()="Выполнено за сегодня:"]]/p[2]') # Счётчик «Выполнено за сегодня»

    #Заказы в работе
    IN_PROCESS_ORDERS = (By.XPATH, './/ul[contains(@class, "OrderFeed_orderList__")][2]/li') # Номера заказов в разделе «В работе»