from src.tools import pdf_tool,web_tool,sql_tool
import os
from langchain_groq import ChatGroq
from langchain_core.messages import AIMessage
from src.state import AgentState
llm=ChatGroq(model="openai/gpt-oss-120b",temperature=0,api_key=os.getenv("GROQ_API_KEY"))
llm_router=ChatGroq(model="openai/gpt-oss-120b",temperature=0,api_key=os.getenv("GROQ_API_KEY"))
#LLM ROUTER
def router(state:AgentState):
    q=state["messages"][-1].content
    promt=f"""you are router agent classify user question into one of:pdf,web,sql
    pdf:questions about leave, policy,manual,pdf content,company
    sql:questions about numbers,table,sales,profit,counts,database
    web:questions about latest news, current event,outside,real-time info
    Question:{q}
    answer with only one word:sql/web/pdf """
    decision=llm_router.invoke(promt).content.strip().lower()
    if "sql" in decision:
        return "sql"
    if "web" in decision:
        return "web"
    return "pdf" 
#PDF AGENT
def pdf_agent(state:AgentState):
    q=state["messages"][-1].content
    context=pdf_tool.invoke(q)
    system="you are a pdf ecpert.answer only from context.if not found say not found.do not guess answer" 
    ans=llm.invoke(f"{system}\ncontext: {context}\nquestion={q}").content
    return {"messages": [AIMessage(content=ans)]}
#SQL AGENT
def sql_agent(state:AgentState):
    q=state["messages"][-1].content
    get_sql=sql_tool
    result=get_sql.invoke(q)
    system="you are a sql expert.answer only from database result.show in table"
    ans=llm.invoke(f"{system}\nDATA:{result}\nQUESTION:{q}").content
    return {"messages": [AIMessage(content=ans)]}
#web agent
def web_agent(state:AgentState):
    q=state["messages"][-1].content
    get_web_tool=web_tool
    result=get_web_tool.invoke(q)
    system="you are a web expert.nswer only from web result. give only latest info"
    ans=llm.invoke(f"{system}\nresult:{result}\nquestion{q}").content
    return {"messages":[AIMessage(content=ans)]}    





