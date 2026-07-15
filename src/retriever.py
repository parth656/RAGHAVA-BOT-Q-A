class retrieve:
    def __init__(self):
        pass
    def top_k(self,question,vector_db,TOP_K):
        retriev=vector_db.as_retriever(search_kwargs={"k":TOP_K})
        retrieve_doc=retriev.invoke(question)
        context="\n\n".join(i.page_content for i  in retrieve_doc)
        return context
    def mnr_retrieval(self,question,vector_db,TOP_K):
        retrieve=vector_db.max_marginal_relevance_search(query=question,k=TOP_K,fetch_k=20,lambda_mult=0)
        retrieve_doc=retrieve.invoke(question)
        context="\n\n".join(i.page_content for i  in retrieve_doc)
        return context