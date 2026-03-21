import requests
import allure
from configuration import BASE_URL
from configuration import RANDOM
from src.pydantic_schemas.post import Post
from src.Classes.get_response import GetResponse

REQUEST_URL = BASE_URL + RANDOM

def test_getting_posts():
    with allure.step("Получаем новый объект API запросом"):
        response = GetResponse(requests.get(url=REQUEST_URL))

    with allure.step("Проверяем что код ответа 200"):
        response.validate_response_code(200)

    with allure.step("Проверяем что далее работаем со словарем"):
        response.assert_data_type()

    with allure.step("Валидируем схему JSON"):
        response.validate_schema_for_joke(Post)

    with allure.step("Проверяем что текст не пустой, выводим текст"):
        response.validate_caregories_is_not_epmty()

    with allure.step("Проверяем что id шуток не совпадают"):
        actual_response = GetResponse(requests.get(url=REQUEST_URL))
        response.assert_ids(actual_response)


