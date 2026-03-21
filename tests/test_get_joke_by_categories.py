import copy
import requests
import allure
from configuration import BASE_URL
from configuration import BY_CATEGORIES
from configuration import CATEGORIES_REQUEST
from src.Classes.get_response import GetResponse

REQUEST_CATEGORIES = BASE_URL + CATEGORIES_REQUEST  # url для получения списка категорий
REQUEST_URL = BASE_URL + BY_CATEGORIES  # url для получения шутки нужной категории
                                        # (категория указывается как + название категории к url)


def test_get_joke_by_categories():
    response_category = GetResponse(requests.get(REQUEST_CATEGORIES))
    category = copy.copy(response_category.response_json)

    with allure.step("""Проверяем что rод ответа 200"""):
        response_category.validate_response_code(200)

    with allure.step("""Проверяем что по всем категориям доступна хотя бы одна шутка"""):
        response_category.validate_joke_by_category(category, REQUEST_URL)
