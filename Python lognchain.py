from langchain_community.document_loaders import UnstructuredFileLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_community.document_loaders import WebBaseLoader


def doc_loaders():
    # 1. Load document
    loader = UnstructuredFileLoader(
        "your_file.txt",
        encoding="utf-8"
    )
    documents = loader.load()
    
def doc_splits()
    # 2. Split document into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        separators=["\n\n", "\n", ".", ","],
        chunk_size=1000,
        chunk_overlap=100
    )

    chunks = text_splitter.split_documents(documents)

def create_embeddings()
    # 3. Create embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

def store_embeddings_chunks()
    # 4. Store embeddings + chunks in Chroma
    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="./chroma_db"
    )
    return vector_db
    
def load_urls()
    url = "https://example.com"
    loader = WebBaseLoader(url)
    documents = loader.load()


    
    
    