from dotenv import load_dotenv
from vdb.qdrant import get_vector_store
from embeddings.jina_embedding_api_service import JinaEmbeddingApiService

load_dotenv(override=False)
embeddings = JinaEmbeddingApiService()




if __name__ == '__main__':
    vs = get_vector_store("VC_None_None")
    arr = vs.similarity_search("number to string")
    print(arr)