from pydantic import BaseModel
from app.retrieval.retrieval_service import RetrievedChunk
from app.schema.token_usage import TokenUsage


class ChatMetadata(BaseModel):
    contextualized_query: str = ""
    generation_time_seconds: float = 0.0
    router_token_usage: TokenUsage | None = None
    generation_token_usage: TokenUsage | None = None
    total_token_usage: TokenUsage | None = None
    used_chunks: list[RetrievedChunk] = None
