# LangGraph + MCP FastAPI Server

이 프로젝트는 FastAPI, LangGraph, MCP(Multi-Channel Platform) Adapter를 활용하여 Notion 페이지 생성과 Slack 알림을 자동화하는 서버입니다.

## 주요 기능
- FastAPI 기반 REST API 제공
- Notion 페이지 자동 생성 (제목, bullet point 입력)
- Notion 페이지 생성 후 Slack 채널로 알림 전송
- LangGraph와 MCP Adapter를 통한 자연어 기반 에이전트 활용

## 폴더/파일 구조
- `main.py` : FastAPI 서버 및 엔드포인트 정의
- `graph.py` : LangGraph 에이전트 생성 로직
- `mcp_client.py` : MCP 클라이언트 및 Notion/Slack 연동 설정
- `.gitignore` : `.env` 등 민감 정보 파일 제외
- `pyproject.toml` : 프로젝트 의존성 및 메타 정보

## 사용법
1. `.env` 파일에 Notion, Slack, OpenAI 관련 토큰 및 환경변수 입력
2. 의존성 설치
   ```bash
   pip install -r requirements.txt
   # 또는
   pip install .
   ```
3. 서버 실행
   ```bash
   uvicorn main:app --reload
   ```
4. API 사용 예시
   - POST `/create-notion`
     ```json
     {
       "title": "페이지 제목",
       "bullets": ["항목1", "항목2"]
     }
     ```

## 환경 변수 예시 (.env)
```
OPENAI_API_KEY=sk-...
NOTION_TOKEN=secret_...
NOTION_PARENT_PAGE_ID=...
SLACK_BOT_TOKEN=xoxb-...
SLACK_TEAM_ID=T...
SLACK_CHANNEL_IDS=C...
```

## 주의사항
- `.env` 파일은 절대 커밋하지 마세요! (이미 git 기록에서 완전히 삭제됨)
- Notion/Slack/OpenAI 토큰은 외부에 노출되지 않도록 주의하세요.

## 라이선스
MIT
