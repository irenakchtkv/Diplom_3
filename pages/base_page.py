from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import allure


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Открыть страницу по переданному URL')
    def open_page(self, url):
        self.driver.get(url)

    @allure.step('Вернуть значение текущего URL')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step('Ожидание полного совпадения URL')
    def wait_for_url(self, url, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.url_to_be(url))

    @allure.step('Ожидание частичного совпадения URL')
    def wait_for_url_contains(self, url_part, timeout=10): 
        return WebDriverWait(self.driver, timeout).until(EC.url_contains(url_part))

    @allure.step('Найти один элемент')
    def find_element(self, locator):
        return self.driver.find_element(*locator)

    @allure.step('Найти несколько элементов')
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step('Ожидание видимости элемента')
    def wait_for_element_visibility(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    @allure.step('Ожидание исчезновения элемента')
    def wait_for_element_invisibility(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))

    @allure.step('Нажатие на элемент')
    def click_on_element(self, locator, timeout=10):
        element = WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))
        if self.driver.capabilities["browserName"] == "firefox":
            self.driver.execute_script("arguments[0].click();", element)
        else:
            element.click()

    @allure.step('Получить текст элемента')
    def get_element_text(self, locator):
        element = self.wait_for_element_visibility(locator)
        return element.text

    @allure.step("Ожидание выполнения переданного условия")
    def wait_for_condition(self, condition, timeout):
        return WebDriverWait(self.driver, timeout).until(condition)

    @allure.step("Ожидание исчезновения указанного текста элемента")
    def wait_for_text_change(self, locator, text, timeout):
        return WebDriverWait(self.driver, timeout).until_not(EC.text_to_be_present_in_element(locator, text))

    @allure.step('Перетащить и отпустить элемент')
    def drag_and_drop_element(self, source_locator, target_locator):
        source = self.wait_for_element_visibility(source_locator)
        target = self.wait_for_element_visibility(target_locator)

        if self.driver.capabilities["browserName"] == "firefox":
            self.driver.execute_script("""
                var source = arguments[0];
                var target = arguments[1];

                var evt = document.createEvent("DragEvent");
                evt.initMouseEvent("dragstart", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
                source.dispatchEvent(evt);

                evt = document.createEvent("DragEvent");
                evt.initMouseEvent("dragenter", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
                target.dispatchEvent(evt);

                evt = document.createEvent("DragEvent");
                evt.initMouseEvent("dragover", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
                target.dispatchEvent(evt);

                evt = document.createEvent("DragEvent");
                evt.initMouseEvent("drop", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
                target.dispatchEvent(evt);

                evt = document.createEvent("DragEvent");
                evt.initMouseEvent("dragend", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
                source.dispatchEvent(evt);
            """, source, target)

        else:
            ActionChains(self.driver).drag_and_drop(source, target).perform()

