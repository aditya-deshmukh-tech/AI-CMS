from app.models.cms_model import Content, VectorModel, CMSContent
from app.dao.cms_dao import cms_dao
from app.dao.vector_dao import cms_vector
from .content_utils import remove_tags, chunk_text
from .llm_service import send_to_llm

class CMSService:
    async def process_content_and_upload(self,content: Content):
        tags_processed = remove_tags(content.content_str)
        rag_chunks = chunk_text(tags_processed)
        vector = VectorModel(
            content_id=content.content_id,
            content_title=content.content_title,
            content_desc=content.content_desc,
            content_str=content.content_str,
            content_chunks=rag_chunks
        )
        cms_content = CMSContent(
            id=str(content.content_id),
            content_title=content.content_title,
            content_desc=content.content_desc,
            content_str=content.content_str,
            content_writers=content.content_writers
        )
        cms_vector.add_to_vector(vector)
        return await cms_dao.create_content(cms_content)

    async def get_content_by_id(self, content_id: int):
        return await cms_dao.get_content(content_id)

    def search_for_content(self, search_str: str):
        return cms_vector.search_doc(search_str)

    async def update_content_by_id(self, content: Content):
        tags_processed = remove_tags(content.content_str)
        rag_chunks = chunk_text(tags_processed)
        vector = VectorModel(
            content_id=content.content_id,
            content_title=content.content_title,
            content_desc=content.content_desc,
            content_str=content.content_str,
            content_chunks=rag_chunks
        )
        cms_content = CMSContent(
            id=str(content.content_id),
            content_title=content.content_title,
            content_desc=content.content_desc,
            content_str=content.content_str,
            content_writers=content.content_writers
        )
        cms_vector.add_to_vector(vector)
        return await cms_dao.update_content(cms_content)

    async def delete_content_by_id(self, content_id: int):
        cms_vector.delete_doc(content_id)
        return await cms_dao.delete_content(content_id)

    async def process_input_query_for_cms(self, input_query: str):
        related_contents = cms_vector.rag_search(input_query)
        response = await send_to_llm(query=input_query, context=related_contents["documents"][0])
        return {"response" : response}


cms_service = CMSService()