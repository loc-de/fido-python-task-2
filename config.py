import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    WEAVIATE_URL = os.environ.get('WEAVIATE_URL')
    WEAVIATE_API_KEY = os.environ.get('WEAVIATE_API_KEY')

    CLASS_NAME = 'note'
