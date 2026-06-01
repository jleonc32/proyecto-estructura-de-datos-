import os
import MySQLdb
import MySQLdb.cursors

class ConnectionPool:
    _config: dict | None = None

    @classmethod
    def initialize(cls):
        if cls._config is None:
                        
            cls._config = dict(
                host=os.getenv("MYSQL_HOST", "localhost"),
                port=int(os.getenv("MYSQL_PORT", "3306")),
                user=os.getenv("MYSQL_USER", "root"),
                passwd=os.getenv("MYSQL_PASSWORD", ""),
                db=os.getenv("MYSQL_DB", "reservas_db"),
                charset="utf8mb4",
                autocommit=False,
            )

    @classmethod
    def get_connection(cls):
        if cls._config is None:
            cls.initialize()
        return MySQLdb.connect(**cls._config)
