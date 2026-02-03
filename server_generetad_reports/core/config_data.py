import os

from dotenv import load_dotenv

load_dotenv()


class ConfigError(Exception):
    pass


class EnvError(Exception):
    def __init__(self, var_name: str):
        self.var_name = var_name

    def __str__(self):
        return f"Environment variable {self.var_name} missing"


class Settings:
    def __init__(self):
        self._required_vars = [
            "DB",
            "DB_DRIVER",
            "DB_USER",
            "DB_USER_PASSWORD",
            "DB_NAME",
            "JWT_SEKRET_KEY",
            "REDIS_HOST"
        ]

        self._validate()

        # url for connect SQL db
        self.DB = os.getenv("DB")
        self.DB_DRIVER = os.getenv("DB_DRIVER")
        self.DB_USER = os.getenv("DB_USER")
        self.DB_USER_PASSWORD = os.getenv("DB_USER_PASSWORD")
        self.DB_HOST = os.getenv("DB_HOST")
        self.DB_PORT = os.getenv("DB_PORT")
        self.DB_NAME = os.getenv("DB_NAME")
        
        # params to jwt
        self.JWT_SEKRET_KEY: str = os.getenv("SEKRET_KEY_FOR_GENERETAD_JWT")
        self.JWT_ALGORITM: str = os.getenv("JWT_ALGHORITM", "HS256")
        self.JWT_ACCESS_TOKEN_EXP_MINUTE: int = int(os.getenv("ACCESS_TOKEN_EXP_MINUTE", 15))
        self.JWT_REFRESH_TOKEN_EXP_DAY: int = int(os.getenv("REFRESH_TOKEN_EXP_DAY", 7))

        # params to Redis
        self.REDIS_HOST: str = os.getenv("REDIS_HOST")
        self.REDIS_PORT: int = int(os.getenv("REDIS_PORT", 6379))
        self.REDIS_DB: int = int(os.getenv("REDIS_DB", 0))

    def _get_required(self, var_name: str):
        var = os.getenv(var_name)
        if var is None:
            raise EnvError(var_name)
        return var

    def _validate(self):
        missing = [i for i in self._required_vars if os.getenv(i) is None]
        if missing:
            raise EnvError(", ".join(missing))
        
    @property
    def redis_url(self):
        return f"redis://{self.REDIS_HOST}:{self.REDIS_PORT}/{self.REDIS_DB}"
    
    @property
    def db_url(self):
        return f"{self.DB}+{self.DB_DRIVER}://{self.DB_USER}:{self.DB_USER_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
    
try:
    settings = Settings()
except EnvError as e:
    import sys
    print(f"Config error: {e}")
    sys.exit(1)