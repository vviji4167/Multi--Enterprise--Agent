from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import PyPDFLoader,TextLoader,Docx2txtLoader
from src.logger import get_logger
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
logger=get_logger("ingest")
embedding=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
def ingest():
    all_doc=[]
    folder="documents"
    for file in os.listdir(folder):
        path=os.path.join(folder,file)
        if not os.path.isfile(path):
            continue
        try:
            if file.endswith(".pdf"):
                loader=PyPDFLoader(path)   
            elif file.endswith(".txt"):
                loader=TextLoader(path)
            elif file.endswith(".docx"):
                loader=Docx2txtLoader(path) 
            else:
                continue
            docs=loader.load()
            print(f"loaded file:{file} {len(docs)} pages")
            all_doc.extend(docs)
        except Exception as e:
            print(f"failed file{file}:{e}")
    try:
        chunks=RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50).split_documents(all_doc)
        print(f"total chunks: {len(chunks)}")
        db=Chroma.from_documents(chunks,embedding=embedding,persist_directory="chroma_db")
        print(f"done files embedded")
    except Exception as e:
            print(f"ingest failed:{e}")
if __name__ == "__main__":
    ingest()            

