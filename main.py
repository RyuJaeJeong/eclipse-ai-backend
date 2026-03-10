import traceback
import uuid

from dotenv import load_dotenv
from fastapi import FastAPI
from langchain_core.documents import Document
from model import Package
from vdb.qdrant import generate_qdrant_id, get_vector_store


load_dotenv(override=False)
app = FastAPI()


@app.post("/workspace")
def workspace(package: Package):
    try:
        pkg_list = package.methods
        col_nm = f"VC_{package.unique_id}_{package.project_nm}"
        docs = [Document(page_content=method.context.snippet, metadata=method.model_dump()) for method in pkg_list]
        uuids = [generate_qdrant_id(method.symbol) for method in pkg_list]
        vector_store = get_vector_store(col_nm)
        vector_store.add_documents(documents=docs, ids=uuids)
        return {"code": 200}
    except Exception as e:
        print(f"### Errors: {e}")
        traceback.print_exc()
        return {"code": 404}


def generate_qdrant_id(symbol: str) -> str:
    return str(uuid.uuid3(uuid.NAMESPACE_DNS, symbol))