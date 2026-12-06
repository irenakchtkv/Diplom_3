import pytest
from urls import URL
from helpers import generate_user_data
from api_client import APIClient
from selenium import webdriver 


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    browser = request.param

    if browser == 'chrome':
        driver = webdriver.Chrome()
    else:
        driver = webdriver.Firefox()

    yield driver

    driver.quit()

@pytest.fixture
def api_client():
    return APIClient()

@pytest.fixture
def user_data():
    return generate_user_data()

@pytest.fixture
def registered_user(api_client, user_data):

    response = api_client.create_user(user_data)

    assert response.status_code == 200

    access_token = response.json()['accessToken']
    refresh_token = response.json()['refreshToken']

    yield access_token, refresh_token

    api_client.delete_user(access_token)

@pytest.fixture
def authorized_user(driver, registered_user):
    access_token, refresh_token = registered_user

    driver.get(URL.MAIN_URL)

    driver.execute_script("localStorage.setItem('accessToken', arguments[0]);", access_token)
    driver.execute_script("localStorage.setItem('refreshToken', arguments[0]);", refresh_token)

    driver.refresh()

    return driver




