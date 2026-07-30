class PostgresClient:
    """Placeholder for the PostgreSQL adapter used by database fixtures."""

    def __init__(self, *args, **kwargs):
        raise NotImplementedError("PostgreSQL support is not configured.")
class PostgresClient:
    """Database adapter interface reserved for PostgreSQL-backed tests."""

    def __init__(self, connection):
        self.connection = connection

    def close(self):
        self.connection.close()
