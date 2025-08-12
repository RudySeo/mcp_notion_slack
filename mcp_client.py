import os
from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient

load_dotenv()

NOTION_TOKEN = os.getenv("NOTION_TOKEN")
PARENT_PAGE_ID = os.getenv("NOTION_PARENT_PAGE_ID")
SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")
SLACK_TEAM_ID = os.getenv("SLACK_TEAM_ID")
SLACK_CHANNEL_IDS = os.getenv("SLACK_CHANNEL_IDS")


async def get_mcp_tools():
    client = MultiServerMCPClient(
        {
            "notionApi": {
                "command": "npx",
                "args": [
                    "-y",
                    "@notionhq/notion-mcp-server",
                ],  # Notion MCP 서버 패키지 실행 (자동 설치)
                "env": {  # 환경 변수 설정
                    "OPENAPI_MCP_HEADERS": f'{{"Authorization": "Bearer {NOTION_TOKEN}", "Notion-Version": "2022-06-28" }}',
                    "NOTION_PARENT_PAGE_ID": f"{PARENT_PAGE_ID}",
                },
                "transport": "stdio",  # 표준 입출력을 통한 통신
            },
            "slack": {
                "command": "docker",
                "args": [
                    "run",
                    "-i",
                    "--rm",
                    "-e",
                    "SLACK_BOT_TOKEN",
                    "-e",
                    "SLACK_TEAM_ID",
                    "-e",
                    "SLACK_CHANNEL_IDS",
                    "mcp/slack",
                ],
                "env": {
                    "SLACK_BOT_TOKEN": SLACK_BOT_TOKEN,
                    "SLACK_TEAM_ID": SLACK_TEAM_ID,
                    "SLACK_CHANNEL_IDS": SLACK_CHANNEL_IDS,
                },
                "transport": "stdio",
            },
        }
    )
    return await client.get_tools()
