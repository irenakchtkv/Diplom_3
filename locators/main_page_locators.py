from selenium.webdriver.common.by import By

class MainPageLocators:

    #Навигация
    CONSTRUCTOR_BUTTON = (By.XPATH, './/a[p[text()="Конструктор"]]')  # кнопка Конструктор
    BURGER_ASSEMBLE_TITLE = (By.XPATH, './/h1[text()="Соберите бургер"]')  # заголовок Соберите бургер
    ORDER_FEED_BUTTON = (By.XPATH, './/a[p[text()="Лента Заказов"]]') # кнопка Лента Заказов
    MAKE_ORDER_BUTTON = (By.XPATH, './/button[text()="Оформить заказ"]') # Кнопка «Оформить заказ»
    
    #Модальное окно с информацией о заказе
    ORDER_CONFIRM_POPUP = (By.XPATH, './/div[p[text()="идентификатор заказа"]]') # Модальное окно подтверждения заказа
    ORDER_NUMBER = (By.XPATH, './/div[p[text()="идентификатор заказа"]]/h2') # Номер оформленного заказа

    #Ингредиенты
    CHOSEN_INGREDIENT = (By.XPATH, './/a[img[@alt="Краторная булка N-200i"]]') # Карточка выбранного ингредиента
    INGREDIENT_COUNTER = (By.XPATH, './/a[img[@alt="Краторная булка N-200i"]]/div[contains(@class, "counter_counter")]/p') # Счётчик краторной булочки
    INGREDIENT_DRAG_AREA = (By.XPATH, './/section[contains(@class, "BurgerConstructor_basket")]') # Область перетаскивания ингредиентов в конструкторе
    INGREDIENT_INSIDE_CONSTRUCTOR = (By.XPATH, './/span[text()="Краторная булка N-200i (верх)"]')  # Добавленная булочка внутри конструктора
    CHOSEN_FILLING = (By.XPATH, './/a[img[@alt="Хрустящие минеральные кольца"]]') # Карточка выбранной начинки

    #Модальное окно с деталями ингредиента
    INGREDIENT_DETAILS_POPUP = (By.XPATH, './/div[h2[text()="Детали ингредиента"]]') # Модальное окно с деталями ингредиента
    INGREDIENT_DETAILS_TITLE = (By.XPATH, './/h2[text()="Детали ингредиента"]') # Заголовок «Детали ингредиента»

    #Общие элементы модальных окон
    CLOSE_MODAL_BUTTON = (By.XPATH, './/button[contains(@class, "Modal_modal__close")]') # Кнопка закрытия модального окна
    