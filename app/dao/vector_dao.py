from app.configurations.chroma_client_config import get_rag_collection, get_search_collection
from app.models.cms_model import VectorModel

class VectorDAO:

    def add_to_vector(self, vectors: VectorModel):
        rag_collection = get_rag_collection()
        search_collection = get_search_collection()
        rag_collection.add(ids=[str(c_id)+"_"+vectors.content_title for c_id in range(len(vectors.content_chunks))], documents=vectors.content_chunks)
        search_collection.add(ids=[str(vectors.content_id)], documents=vectors.make_indexable_str(), metadatas=[
            {"content_id":vectors.content_id, "title":vectors.content_title, "desc":vectors.content_desc}
        ])

    def search_doc(self, search_str: str):
        collection = get_search_collection()
        result_list = collection.query(query_texts=[search_str], n_results=5)
        return result_list["metadatas"]

    def rag_search(self, query_str: str):
        collection = get_rag_collection()
        return collection.query(query_texts=[query_str], n_results=2)

    def delete_doc(self, content_id: int):
        rag_collection = get_rag_collection()
        search_collection = get_search_collection()
        rag_collection.delete(ids=[str(content_id)])
        search_collection.delete(ids=[str(content_id)])

cms_vector = VectorDAO()