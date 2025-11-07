
from fastapi import HTTPException

from app.models.cms_model import Content, CMSContent


class CMSDAO:
    async def create_content(self, content: CMSContent):
        doc = await CMSContent.get(content.id)
        if doc is not None:
            raise HTTPException(status_code=400, detail="content already exist")
        await content.insert()
        return content

    async def get_content(self, content_id: int):
        doc = await CMSContent.get(str(content_id))
        if doc is None:
            raise HTTPException(status_code=404, detail="content not exist")
        return doc

    async def update_content(self, content: CMSContent):
        doc = await CMSContent.get(content.id)
        if doc is None:
            raise HTTPException(status_code=404, detail="content not exist")
        await doc.set(dict(content))
        return content

    async def delete_content(self, content_id: int):
        doc = await CMSContent.get(content_id)
        if doc is None:
            raise HTTPException(status_code=404, detail="content not exist")
        await doc.delete()
        return {"deleted" : "True"}


cms_dao = CMSDAO()