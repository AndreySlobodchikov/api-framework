from jsonschema import validate  # validate проверяет: соответствует ли JSON-объект заданной схеме

# проверка структуры JSON-ответа по JSON Schema
def assert_json_schema(obj, schema):
    # instance=obj - сам JSON ответ
    # schema=schema - эталонная структура
    validate(instance=obj, schema=schema)

# проверка HTTP статуса ответа
def assert_status_code(response, expected_code=200):
    assert response.status_code == expected_code, (
        f"Expected {expected_code}, got {response.status_code}"
    )