import uuid

from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, VectorParams

from embeddings.jina_embedding_api_service import JinaEmbeddingApiService




def generate_qdrant_id(symbol: str) -> str:
    return str(uuid.uuid3(uuid.NAMESPACE_DNS, symbol))


def get_vector_store(col_nm: str, create_if_not_exist: bool = True):
    """
    vector store를 반환합니다.
    :param col_nm 컬렉션 명
    :param create_if_not_exist 컬렉션 생성 여부
    :return langchain_qdrant vector store
    """
    client = QdrantClient(path="./data")
    exist = client.collection_exists(col_nm)
    vector_store = None
    if exist:
        vector_store = QdrantVectorStore(
            client=client,
            collection_name=col_nm,
            embedding=JinaEmbeddingApiService()
        )
    if not exist and create_if_not_exist:
        client.create_collection(
            collection_name=col_nm,
            vectors_config=VectorParams(size=768, distance=Distance.COSINE)
        )
        vector_store = QdrantVectorStore(
            client=client,
            collection_name=col_nm,
            embedding=JinaEmbeddingApiService()
        )
    return vector_store
