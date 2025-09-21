# from pydantic import Field
# from pydantic_settings import BaseSettings
#
#
# class APISettings(BaseSettings):
# 	SEARCH_PAGE: str = Field("https://emex.ru/api/search/", alias="SEARCH_PAGE")
#
#
# class Settings(BaseSettings):
# 	api: APISettings = APISettings()
#
# 	class Config:
# 		extra = "forbid"  # Это значение по умолчанию, можно явно указать
# 		env_file = ".env"
#
# settings = Settings()
