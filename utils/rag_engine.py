from llama_index.llms.openai import OpenAI
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.embeddings.openai import OpenAIEmbedding
import os
from dotenv import load_dotenv

load_dotenv()

def load_pdf_and_create_index(pdf_dir: str):
    docs = SimpleDirectoryReader(pdf_dir).load_data()

    llm = OpenAI(model="gpt-3.5-turbo", api_key=os.getenv("OPENAI_API_KEY"))

    # ✅ Set global settings (this applies to the whole session)
    Settings.llm = llm
    Settings.embed_model = OpenAIEmbedding(model="text-embedding-3-small")

    # Build index
    index = VectorStoreIndex.from_documents(docs)
    return index

def get_query_engine(index):
    return index.as_query_engine()
