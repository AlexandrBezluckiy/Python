from pydantic import BaseModel, field_validator
from src.enums.global_enums import GlobalErrorMessages


class Post(BaseModel):
    categories: list[str]
    created_at: str
    icon_url: str
    id: str
    updated_at: str
    url: str
    value: str

    @field_validator('value')
    def validate_text_pd(cls, value):
        if not (value):
            raise ValueError(GlobalErrorMessages.WRONG_FIELD_DATA.value)
        else:
            return value

    @field_validator('id')
    def validate_id(cls, id):
        if not (id):
            raise ValueError(GlobalErrorMessages.WRONG_FIELD_DATA.value)
        else:
            return id

# Для обычного запроса категория всегда пустая. Поэтому эту проверку отключим.
#     @field_validator('categories')
#     def validate_id(cls, categories):
#         if len(categories) == 0:
#             raise ValueError(GlobalErrorMessages.WRONG_FIELD_DATA.value)
#         else:
#             return categories