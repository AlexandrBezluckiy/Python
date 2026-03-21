from configuration import BASE_URL
from configuration import CATEGORIES_REQUEST
import allure
import requests
from src.pydantic_schemas.categories import Categories
from src.Classes.get_response import GetResponse

REQUEST_URL = BASE_URL + CATEGORIES_REQUEST

def test_get_categories_list():
    with allure.step("Получаем новый объект API запросом"):
        response = GetResponse(requests.get(url=REQUEST_URL))

    with allure.step("Проверяем что код ответа 200"):
        response.validate_response_code(200)

    with allure.step("Проверяем что список категорий не пустой."):
        response.validate_caregories_is_not_epmty()

    with allure.step("Проверяем что вернулись ожидаемые категории."):
        response.validate_schema_for_categories(Categories)
