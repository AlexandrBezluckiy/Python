import requests
import allure
from configuration import BASE_URL
from configuration import QUERY
from src.Classes.get_response import GetResponse

param = 'death'
REQUEST_URL = BASE_URL + QUERY + param

def test_get_random_joke_by_query():
    response_query = GetResponse(requests.get(REQUEST_URL))

    with allure.step("""Проверяем код ответа по заданному url"""):
        response_query.validate_response_code(200)

    with allure.step("""Проверяем что вернулся хотя бы один ответ"""):
        response_query.response_exist()

    with allure.step("""Проверяем что данные счетчика соответствуют реальному колчеству ответов"""):
        response_query.validate_total()