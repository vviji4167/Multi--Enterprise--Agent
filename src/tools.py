import os,traceback
from dotenv import load_dotenv
load_dotenv()
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from tavily import TavilyClient
from langchain_core.tools import tool
from src.logger import get_logger
import psycopg2
logger=get_logger("tools")
embeddings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
tavily=TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def pdf_tool(query :str) -> str:
    """search and answer from uploaded pdf documents."""   
    try:
        db=Chroma(persist_directory="chroma_db", embedding_function=embeddings)
        docs=db.similarity_search(query,k=3)
        if not docs:
            return"No info found in pdf."
        return"\n\n".join([d.page_content for d in docs])
    except Exception as e:
        logger.error(f"pdf failed:{e}| {traceback.format_exc()}")
        return"PDF failed"

@tool
def sql_tool(query :str) -> str:
     """Run sql query on database and return results.""" 
     conn=None
     try:
        b
        conn=psycopg2.connect(host=os.getenv("DB_HOST"),port=os.getenv("DB_PORT","5432") ,dbname=os.getenv("DB_NAME", "postgres") , user=os.getenv("DB_USER") ,password=os.getenv("DB_PASSWORD"),sslmode="require",ssl_min_protocol_version="TLSv1.2")
        cur=conn.cursor()
        cur.execute("SELECT name,salary,department from employees LIMIT 5")
        employes=cur.fetchall()
        cur.execute("SELECT customer,amount,status from invoices LIMIT 5")
        invoices=cur.fetchall()
        cur.close()
        if not employes and not invoices:
            return "database connected.but no data found in employes and invoices"
        return f"employes:{employes}\n invoices:{invoices}"
     except Exception as e:
        logger.error(f"sql faild:{e}|{traceback.format_exc()}") 
        return "sql failed"
     finally:
        if conn:
            conn.close()    
@tool
def web_tool(query:str) -> str:
     """search the web for information.""" 
     try:
        res=tavily.search(query=query,max_results=3, include_answer=True)
        return f"answer:{res.get('answer')}"
     except Exception as e:
        logger.error(f"web search failed:{e}|{traceback.format_exc()}")
        return "web search  failed"

