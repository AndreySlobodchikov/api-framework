# Описание структуры пользователя в API (JSON Schema)

user_schema = {

    "type": "object",

    "required": [
        "id",
        "name",
        "username",
        "email"
    ],

    "properties": {

        "id": {
            "type": "integer"
        },

        "name": {
            "type": "string"
        },

        "username": {
            "type": "string"
        },

        "email": {
            "type": "string"
        }
    }
}