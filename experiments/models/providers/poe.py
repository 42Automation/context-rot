import os
from typing import Any

from openai import OpenAI

from .openai import OpenAIProvider


class PoeProvider(OpenAIProvider):
    def get_client(self) -> Any:
        return OpenAI(
            api_key=os.getenv("POE_API_KEY"), base_url=os.getenv("POE_BASE_URL")
        )
