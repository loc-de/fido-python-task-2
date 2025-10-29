import weaviate
from weaviate.classes.init import Auth
from weaviate.classes.config import Configure
from config import Config

client = weaviate.connect_to_weaviate_cloud(
    cluster_url=Config.WEAVIATE_URL,
    auth_credentials=Auth.api_key(Config.WEAVIATE_API_KEY)
)


def init():
    if client.collections.exists(Config.CLASS_NAME):
        return

    client.collections.create(
        name=Config.CLASS_NAME,
        vector_config=Configure.Vectors.text2vec_weaviate(),
        properties=[
            weaviate.classes.config.Property(
                name='text',
                data_type=weaviate.classes.config.DataType.TEXT,
            )
        ]
    )
