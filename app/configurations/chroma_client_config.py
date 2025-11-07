from app.models.cms_model import VectorModel

import chromadb

# Global variables to hold the singleton client and collection
_chroma_client = None
search_collection = None
rag_collection = None

def get_chroma_client() -> chromadb.PersistentClient:
    global _chroma_client
    if _chroma_client is None:
        _chroma_client = chromadb.PersistentClient(path="./chroma_store")
    return _chroma_client


def get_search_collection() -> chromadb.Collection:
    global search_collection
    if search_collection is None:
        client = get_chroma_client()
        search_collection = client.get_or_create_collection(name="search_collection")
    return search_collection

def get_rag_collection() -> chromadb.Collection:
    global rag_collection
    if rag_collection is None:
        client = get_chroma_client()
        rag_collection = client.get_or_create_collection(name="rag_collection")
    return rag_collection