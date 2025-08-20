from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    GOOGLE_TOKEN_ID: str = "fdfefefgstgsg1133fw3gv"
    sqlite_db_name: str = "pomodoro.sqlite"
