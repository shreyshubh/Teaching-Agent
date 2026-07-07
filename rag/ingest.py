from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pathlib import Path
from langchain_chroma import Chroma
from rag.embeddings import embeddings

def load_pdf (pdf_path: str):
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()
    return documents

def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    chunks = splitter.split_documents(documents)
    return chunks

def store(chunks):
    vectordb = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="database/chroma_db"
    )
    return vectordb

def ingest_pdf(pdf_path: str):

    documents = load_pdf(pdf_path)

    chunks = split_documents(documents)

    vectordb = store(chunks)

    return vectordb
    