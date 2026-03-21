from src.enums.global_enums import GlobalErrorMessages
import requests


class GetResponse:
    def __init__(self, response):
        self.response = response
        self.response_status_code = response.status_code
        self.response_json = response.json()

    """Проверяем что код ответа 200"""
    def validate_response_code(self, code):
        assert self.response_status_code == code, GlobalErrorMessages.WRONG_STATUS_CODE.value

    """Проверяем что далее работаем со словарем"""
    def assert_data_type(self):
        assert isinstance(self.response_json, dict), GlobalErrorMessages.WRONG_DATA_IN_JSON.value

    """Валидируем схему JSON для рандомной шутки"""
    def validate_schema_for_joke(self, schema):
        schema(**self.response_json)

    """Валидируем схему JSON для списка категорий шуток"""
    def validate_schema_for_categories(self, schema):
        schema(response_json=self.response_json)

    """Проверяем что текст шутки не пустой"""
    def validate_text(self):
        assert self.response_json['value'], GlobalErrorMessages.WRONG_FIELD_DATA.value

    """Проверяем что список категорий, содержит категории"""
    def validate_caregories_is_not_epmty(self):
        assert len(self.response_json), GlobalErrorMessages.WRONG_CATEGORIES.value

    """Проверяем что id шуток не совпадают"""
    def assert_ids(self, actual_response):
        expected_id = self.response_json['id']
        actual_id = actual_response.response_json['id']
        assert expected_id != actual_id

    """проверяем что по каждой категории возвращается код 200 и текст не пустой"""
    def validate_joke_by_category(self, category, url):
        for item in category:
            url_for_category = url + item
            response_joke = GetResponse(requests.get(url_for_category))
            response_joke.validate_response_code(200)
            response_joke.validate_text()

    """Проверяем что при поиске по заданному слову возвращается хотя бы один ответ"""
    def response_exist(self):
        assert (self.response_json['result']), GlobalErrorMessages.ERROR_NO_DATA.value

    """Проверяем что данные счетчика соответствуют реальному колчиству ответов"""
    def validate_total(self):
        assert self.response_json['total'] == len(self.response_json['result'])
