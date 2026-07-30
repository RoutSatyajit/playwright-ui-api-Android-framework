verify_auth_schema = {
    "type": "object",
    "properties": {
        "session": {
            "type": "object",
            "properties": {
                "accessToken": {
                    "type": "object",
                    "required": ["tokenValue"]
                },
                "refreshToken": {
                    "type": "object",
                    "required": ["tokenValue"]
                },
                "appIdentifierToken": {
                    "type": "string"
                }
            }
        },
        "status": {
            "type": "string"
        }
    },
    "required": ["status", "session"]
}