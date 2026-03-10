from pydantic import BaseModel
from typing import List, Optional


class Context(BaseModel):
    file_path: Optional[str] = None
    file_name: Optional[str] = None
    struct_name: Optional[str] = None
    snippet: Optional[str] = None


class Method(BaseModel):
    symbol: Optional[str] = None
    name: Optional[str] = None
    signature: Optional[str] = None
    code_type: Optional[str] = None
    docstring: Optional[str] = None
    context: Optional[Context] = None


class Package(BaseModel):
    unique_id: Optional[str] = None
    project_nm: Optional[str] = None
    methods: Optional[List[Method]]
