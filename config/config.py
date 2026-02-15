from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    model_name: str
    api_keys: list
    openai_base_url: str = ''
    retries: int = 10
    tesseract_cmd: str = ''
    ocr_lang: str = 'eng'
    from_lang: str = 'en'
    to_lang: str = 'ru'

    class Config:
        env_file = '.env'
        
settings = Settings() # type: ignore[call-arg]
