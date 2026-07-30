class TokenManager:

    access_token = None
    refresh_token = None
    app_identifier_token = None

    @classmethod
    def set_tokens(cls, response):

        cls.access_token = response["session"]["accessToken"]["tokenValue"]

        cls.refresh_token = response["session"]["refreshToken"]["tokenValue"]

        cls.app_identifier_token = response["session"]["appIdentifierToken"]