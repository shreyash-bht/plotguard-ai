from langchain_core.messages import UsageMetadata
from pydantic import BaseModel


class TokenUsage(BaseModel):
    input_tokens: int = 0
    output_tokens: int = 0
    total_tokens: int = 0

    @classmethod
    def from_usage_metadata(cls, usage: UsageMetadata | None) -> "TokenUsage | None":
        if not usage:
            return None
        input_tokens = usage.get("input_tokens", 0) or 0
        output_tokens = usage.get("output_tokens", 0) or 0
        total_tokens = usage.get("total_tokens") or (input_tokens + output_tokens)
        return cls(
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            total_tokens=total_tokens,
        )

    @classmethod
    def sum(cls, *usages: "TokenUsage | None") -> "TokenUsage | None":
        present = [usage for usage in usages if usage is not None]
        if not present:
            return None
        return cls(
            input_tokens=sum(usage.input_tokens for usage in present),
            output_tokens=sum(usage.output_tokens for usage in present),
            total_tokens=sum(usage.total_tokens for usage in present),
        )
