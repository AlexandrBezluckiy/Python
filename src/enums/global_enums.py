from enum import Enum


class GlobalErrorMessages(Enum):
    WRONG_STATUS_CODE = "Status code is not equals to expected."
    WRONG_FIELD_DATA = "Field is empty."
    WRONG_DATA_IN_JSON = "Json data contains error."
    WRONG_CATEGORIES = "No categories in response."
    ERROR_NO_DATA = 'No data for this query.'