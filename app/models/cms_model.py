from pydantic import BaseModel, Field
from beanie import Document


class Content(BaseModel):
    content_id: int
    content_title: str
    content_desc: str
    content_str: str
    content_writers: list[str]

class InputQuery(BaseModel):
    query_str: str

class CMSContent(Document):
    id: str = Field(alias="_id") # maps our id with mongodb _id
    content_title: str
    content_desc: str
    content_str: str
    content_writers: list[str]

    class Settings:
        name = "CMS"

# may not need later just for POC
class VectorModel:

    def __init__(self, content_id, content_title, content_desc, content_str, content_chunks):
        self.content_id: int = content_id
        self.content_title: str = content_title
        self.content_desc: str = content_desc
        self.content_str: str = content_str
        self.content_chunks: list = content_chunks

    def make_indexable_str(self):
        return self.content_title + self.content_desc + self.content_str

