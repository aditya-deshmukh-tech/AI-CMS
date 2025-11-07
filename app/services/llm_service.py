import httpx
import logging
from app.core.config import settings

from fastapi import HTTPException

logger = logging.getLogger(__name__)

def get_system_rag_prompt():
    return """You are an intelligent assistant integrated into a Content Management System (CMS). 
Your task is to answer the user's query using only the information provided in the retrieved context sections below.

If the answer is not contained in the context, say you don’t have enough information to answer confidently.

Be concise, factual, and clear. 
If relevant, summarize or format the answer in a structured way (e.g., bullet points, numbered steps, or short paragraphs).
"""

def get_user_rag_prompt(query: str, context: list):
    return f"""
    User Query:
{query}

Context Documents:
{"\n".join(context)}

Instructions:
- Use only the information from the context documents to answer the query.
- Do not include irrelevant or fabricated information.
- If multiple context documents provide related information, synthesize them into a coherent answer.
- If the answer is not found, respond with:
  "I don’t have enough information in the provided context to answer that."
    """

async def send_to_llm(query: str, context: list):
    headers = {"Authorization": f"Bearer {settings.llm_auth_key}"}
    llm_payload = {
        "model": settings.llm_model,
        "max_tokens": 10000,
        "temperature": 0,
        "messages": [
            {
                "role": "user",
                "content": get_user_rag_prompt(query=query, context=context)
            },
            {
                "role": "assistant",
                "content": get_system_rag_prompt()
            }
        ]
    }

    response_json = {}

    async with httpx.AsyncClient(verify=False) as client:
        try:
            logger.info("sending to llm")
            logger.info("waiting for llm response")
            response = await client.post(settings.llm_url, json=llm_payload, headers=headers)
            response.raise_for_status()
            # handle raised exception if any
        except httpx.HTTPStatusError as exc:
            logger.error(exc.__str__())
            raise HTTPException(status_code=501, detail=exc.__str__())
        except httpx.RequestError as reerr:
            logger.error(reerr.__str__())
            raise HTTPException(status_code=501, detail=reerr.__str__())

        if response.status_code != 200:
            logger.error("returned response status other than 200")
            raise HTTPException(status_code=response.status_code, detail="Failed to POST response")
        response_json = response.json()["choices"][0]["message"]

    return response_json.get("content")

