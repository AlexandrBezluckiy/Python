from pydantic import BaseModel, field_validator
from src.enums.global_enums import GlobalErrorMessages

class Categories(BaseModel):
    response_json: list[str]

    @field_validator('response_json')
    def validate_categories(cls, response_json):
        #response_json.append('jews')
        actual_list = response_json
        example_categories_list = ['animal', 'career', 'celebrity', 'dev', 'explicit', 'fashion', 'food', 'history', 'money', 'movie', 'music', 'political', 'religion', 'science', 'sport', 'travel']
        assert (set(actual_list) == set(example_categories_list)), GlobalErrorMessages.WRONG_CATEGORIES.value
        return response_json