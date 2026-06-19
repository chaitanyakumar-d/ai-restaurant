import os
import glob
from typing import List
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader, UnstructuredExcelLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
import pandas as pd

# Load environment variables
load_dotenv()

DATA_DIR = "data"
VECTOR_DB_DIR = "vector_db"

def load_documents() -> List[Document]:
    documents = []
    
    # Load PDFs
    pdf_files = glob.glob(os.path.join(DATA_DIR, "*.pdf"))
    for pdf_file in pdf_files:
        print(f"Loading PDF: {pdf_file}")
        loader = PyPDFLoader(pdf_file)
        documents.extend(loader.load())

    # Load Excel files
    excel_files = glob.glob(os.path.join(DATA_DIR, "*.xlsx"))
    for excel_file in excel_files:
        print(f"Loading Excel: {excel_file}")
        # Using pandas for simpler excel loading if unstructured is not preferred, 
        # but let's try to convert rows to documents
        df = pd.read_excel(excel_file)
        for index, row in df.iterrows():
            content = "\n".join([f"{col}: {val}" for col, val in row.items() if pd.notna(val)])
            metadata = {"source": excel_file, "row": index}
            documents.append(Document(page_content=content, metadata=metadata))
            
    return documents

def ingest_data():
    print("Starting data ingestion...")
    
    # 1. Load Documents
    docs = load_documents()
    if not docs:
        print("No documents found in data/ directory.")
        return

    print(f"Loaded {len(docs)} documents.")

    # 2. Split Text
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        add_start_index=True,
    )
    splits = text_splitter.split_documents(docs)
    print(f"Split into {len(splits)} chunks.")

    # 3. Store in Vector DB
    if splits:
        embeddings = OpenAIEmbeddings()
        vectorstore = Chroma.from_documents(
            documents=splits,
            embedding=embeddings,
            persist_directory=VECTOR_DB_DIR
        )
        print(f"Data ingested into ChromaDB at {VECTOR_DB_DIR}")
    else:
        print("No content to ingest.")

if __name__ == "__main__":
    ingest_data()
