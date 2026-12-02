import os
from src.agents import pdf_agent, web_agent, sql_agent, router
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from src.state import AgentState

def build_graph():
    builder = StateGraph(AgentState)
    builder.add_node("pdf_agent", pdf_agent)
    builder.add_node("sql_agent", sql_agent)
    builder.add_node("web_agent", web_agent)
    builder.add_conditional_edges(START, router, {"pdf": "pdf_agent", "sql": "sql_agent", "web": "web_agent"})
    builder.add_edge("pdf_agent", END)
    builder.add_edge("sql_agent", END)
    builder.add_edge("web_agent", END)
    checkpointer = InMemorySaver()

    graph = builder.compile(checkpointer=checkpointer)
    return graph

graph = build_graph()