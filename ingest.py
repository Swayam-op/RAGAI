# ingest.py

import os
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

from config import DATA_PATH, CHROMA_PATH


def load_documents():
    """
    Load all .md files from the data directory.
    Each file becomes a Document object.
    Metadata automatically includes source file path.
    """
    loader = DirectoryLoader(
    "data",
    glob="**/*.md",
    loader_cls=TextLoader
    )
    documents = loader.load()
    return documents


def split_documents(documents):
    """
    Split documents into smaller chunks.
    Overlap helps maintain context between chunks.
    """
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    chunks = text_splitter.split_documents(documents)
    return chunks


def add_metadata(chunks):
    """
    Add custom metadata to each chunk.
    This can later help in filtering or showing source.
    """
    for i, chunk in enumerate(chunks):
        chunk.metadata["chunk_id"] = i
    return chunks


def create_vector_store(chunks):
    """
    Convert chunks to embeddings and store in Chroma DB.
    """
    embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001", 
    # task_type="retrieval_document"
    )
    
    try:
        vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="./chroma_db"
        )
        print("Successfully embedded and saved to ChromaDB!")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    docs = load_documents()
    chunks = split_documents(docs)
    chunks = add_metadata(chunks)
    create_vector_store(chunks)