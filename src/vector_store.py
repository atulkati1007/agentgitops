from langchain.text_splitter import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders.csv_loader import CSVLoader
from langchain_huggingface import HuggingFaceEmbeddings
#from langchain_community.embeddings import CohereEmbeddings
from langchain_cohere import CohereEmbeddings, ChatCohere
import os

from dotenv import load_dotenv, find_dotenv

_ = load_dotenv(find_dotenv(),override=True)

cohere_api_key = os.getenv("COHERE_API_KEY")


class VectorStoreBuilder:
    def __init__(self, csv_path:str, persist_dir:str="chorma_db"):
        self.csv_path = csv_path
        self.persist_dir = persist_dir
        self.embeddings = CohereEmbeddings(cohere_api_key=cohere_api_key, model ="embed-english-v3.0")

    def build_and_save_vectorstore(self):
        loadder = CSVLoader(file_path=self.csv_path, encoding="utf-8", metadata_columns=[])
        data = loadder.load()
        text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=0)
        docs = text_splitter.split_documents(data)
        db = Chroma.from_documents(docs, 
            self.embeddings, 
            persist_directory=self.persist_dir)
        
        db.persist()

    def load_vector_store(self):
        return Chroma(persist_directory=self.persist_dir, 
            embedding_function=self.embeddings)




    