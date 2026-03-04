from typing import Protocol


class LLMProvider(Protocol):
    # Any class with a matching chat() method satisfies this Protocol — no inheritance needed
    def chat(self, messages: list[dict], **kwargs) -> str:
        ...
