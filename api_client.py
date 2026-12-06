import requests
import allure
from urls import URL

class APIClient:

    @allure.step("Отправка запроса на создание пользователя")
    def create_user(self, payload):
        return requests.post(f"{URL.MAIN_URL}{URL.CREATE_USER}", json=payload)

    @allure.step("Отправка запроса на удаление пользователя")
    def delete_user(self, token):
        return requests.delete(f"{URL.MAIN_URL}{URL.DELETE_USER}", headers={"Authorization": token})

    