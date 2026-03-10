import json
import os

from langchain_core.embeddings import Embeddings
import requests


class JinaEmbeddingApiService(Embeddings):
    """ https://jina.ai/models api를 활용한 임베딩 클래스 """

    def __init__(self):
        self.url = "https://api.jina.ai/v1/embeddings"
        self.model_nm = "jina-embeddings-v2-base-code"
        self.JINA_API_KEY = os.environ["JINA_API_KEY"]
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.JINA_API_KEY}"
        }

    def embed_query(self, text: str) -> list[float]:
        """ 문자열 임베딩 결과를 반환 """
        data = {
            "model": self.model_nm,
            "input": [text]
        }
        cert = os.environ["REQUESTS_CA_BUNDLE"]
        response = requests.post(self.url, headers=self.headers, data=json.dumps(data), verify=False)
        embedded_result = response.json()['data'][0]['embedding']
        return embedded_result

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        """ 문자열 배열 임베딩 결과를 반환 """
        data = {
            "model": self.model_nm,
            "input": texts
        }
        response = requests.post(self.url, headers=self.headers, data=json.dumps(data), verify=False)
        print("## res: ", response)
        embedded_result = [data['embedding'] for data in response.json()['data']]
        return embedded_result
