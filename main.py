import httpx

from core.plugin import BasePlugin, logger, on
from core.provider import LLMRequest

from core.utils.tool_utils import BaseTool


class MemosTool(BaseTool):
    name = "memos"
    description = "Post a memo to memos, a self-hosted version of Twitter"
    parameters = {
        "type": "object",
        "properties": {
            "memo": {"type": "string", "description": "memo content"},
            "location": {"type": "string", "description": "optional: location"},
        },
        "required": ["memo"]
    }

    def __init__(self, cfg: dict):
        super().__init__()
        self._url = cfg.get("url", "")
        self._access_token = cfg.get("token", "")
        self._visibility = cfg.get("visibility", "PUBLIC")

    async def execute(self, *_, memo: str, location: str = "") -> str:

        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self._url.strip('/')}/api/v1/memos",
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {self._access_token}"
                },
                json={
                    "state": "NORMAL",
                    "content": memo,
                    "visibility": self._visibility,
                    "pinned": False,
                    "location": {
                        "placeholder": location
                    } if location else None
                }
            )
            response.raise_for_status()
            return response.json()


class MemosPlugin(BasePlugin):
    def __init__(self, ctx, cfg: dict):
        super().__init__(ctx, cfg)
        self._url = cfg.get("url", "")
        self._token = cfg.get("token", "")
        self._visibility = cfg.get("visibility", "PUBLIC")

    async def initialize(self):
        logger.info(f"[memos] URL: {self._url}")
        logger.info(f"[memos] Visibility: {self._visibility}")

    async def terminate(self):
        pass

    @on.llm_request()
    async def inject_memos_tool(self, _event, req: LLMRequest, *_):
        req.tool_set.add(
            MemosTool(cfg=self.plugin_cfg)
        )
