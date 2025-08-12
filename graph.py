# app/graph.py
from langgraph.prebuilt import create_react_agent
from mcp_client import get_mcp_tools
from langchain.chat_models import init_chat_model


async def make_graph():
    tools = await get_mcp_tools()
    model = init_chat_model("gpt-4.1")
    agent = create_react_agent(
        model,
        tools,
        prompt="Use the tools provided to you to answer the user's question",
    )
    return agent
