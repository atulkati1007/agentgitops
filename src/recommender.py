from langchain.chains import RetrievalQA    
from langchain_groq import ChatGroq
from src.prompt_template import get_anime_prompt


class AnimeRecommender:
    def __init__(self, retriever, api_key:str, model_name:str):
        self.llm = ChatGroq(api_key=api_key, model_name=model_name, temperature=0)
        self.prompt =get_anime_prompt()
        self.retriever = retriever
        
        self.qa_chain = RetrievalQA.from_chain_type(
            llm= self.llm,
            chain_type="stuff",
            retriever= self.retriever,
            return_source_documents= True,
            chain_type_kwargs={"prompt": self.prompt}
        )

    def get_recommendation(self, query:str):
        response = self.qa_chain.invoke({"query": query})
        return response['result']


    




    def _build_qa_chain(self):
        return RetrivalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.vector_store.as_retriever(search_kwargs={"k": 3}),
            return_source_documents=True,
            chain_type_kwargs={"prompt": self.prompt}
        )

    def recommend_anime(self, question: str):
        response = self.qa_chain.invoke({"query": question})
        return response["result"]