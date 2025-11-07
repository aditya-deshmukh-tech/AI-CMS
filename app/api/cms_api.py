from fastapi import APIRouter
from app.models.cms_model import Content, InputQuery
from app.services.cms_services import cms_service

router = APIRouter()


@router.post("/content/create")
async def create_content(content: Content):
    return await cms_service.process_content_and_upload(content)

@router.get("/content/{content_id}")
async def get_content(content_id: int):
    return await cms_service.get_content_by_id(content_id)

@router.post("/content/search")
def search_content(input_query: InputQuery):
    return cms_service.search_for_content(input_query.query_str)

@router.put("/content/update")
async def update_content(updated_content: Content):
    return await cms_service.update_content_by_id(updated_content)

@router.delete("/content/{content_id}")
async def delete_content(content_id: int):
    return await cms_service.delete_content_by_id(content_id)

@router.post("/content/query")
async def process_query_for_cms(input_query: InputQuery):
    return await cms_service.process_input_query_for_cms(input_query.query_str)
