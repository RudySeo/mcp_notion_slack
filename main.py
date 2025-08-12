import os
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from graph import make_graph

load_dotenv()
PARENT_PAGE_ID = os.getenv("NOTION_PARENT_PAGE_ID")
app = FastAPI(title="LangGraph + MCP FastAPI Server")
SLACK_CHANNEL_IDS = os.getenv("SLACK_CHANNEL_IDS")


class NotionRequest(BaseModel):
    title: str
    bullets: list[str]


@app.post("/create-notion")
async def create_notion_page(req: NotionRequest):
    agent = await make_graph()
    bullet_points = "\n".join(f"- {item}" for item in req.bullets)

    prompt = (
        f"Create a Notion page titled '{req.title}' "
        f"under the parent page with ID '{PARENT_PAGE_ID}', "
        f"with bullet points:\n{bullet_points}\n\n"
        f"After the Notion page is successfully created, "
        f"send a Slack notification message "
        f"'Notion page titled \"{req.title}\" has been created' "
        f"to Slack channel ID(s): <@{SLACK_CHANNEL_IDS}>."
    )

    response = await agent.ainvoke({"messages": prompt})
    return {"response": response}
