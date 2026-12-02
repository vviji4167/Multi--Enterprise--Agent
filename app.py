from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from langchain_core.messages import HumanMessage

from src.graph import graph
import os
app=FastAPI(title="Eenterprise multi AI agent")
app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_credentials=True,allow_methods=["*"],allow_headers=["*"],)

class ChatRequest(BaseModel):
    question: str
    thread_id: str ='user-1'

@app.post("/chat")
def chat(req:ChatRequest):
    try:
        config={"configurable":{"thread_id":req.thread_id}}
        result=graph.invoke({"messages":[HumanMessage(content=req.question)]},config=config)
        return{"answer": result["messages"][-1].content,"route":"multiagent"} 
    except Exception as e:
        print(f"error:{e}")
        return{"answer": f"sorry,error:{str(e)}","router":"error"}
   


@app.get("/")  
def home():
    return {"message":"Enterprise multi AI agent is running"}