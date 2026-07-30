# api/schemas/auth_schema.py

generate_auth_response_schema = {
    "type": "object",
    "properties": {
        "authorizationCode": {
            "type": "string"
        },
        "status": {
            "type": "string"
        }
    },
    "required": [
        "authorizationCode",
        "status"
    ]
}