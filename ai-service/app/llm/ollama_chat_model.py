from langchain_ollama import ChatOllama
from langchain_core.messages import UsageMetadata
from app.llm.chat_model import ChatModel


class OllamaChatModel(ChatModel):
    def __init__(self, ollama_llm_model, base_url):
        super().__init__()
        self.llm = ChatOllama(
            model=ollama_llm_model,
            base_url=base_url,
            temperature=0.2
        )

    def ask_llm(self, messages, max_tokens: int | None = None) -> tuple[str, UsageMetadata]:
        llm = self.llm.bind(options={"num_predict": max_tokens}) if max_tokens else self.llm
        response = llm.invoke(messages)
        return response.content, response.usage_metadata

    def with_structured_output(self, output_schema, include_raw: bool = False):
        return self.llm.with_structured_output(output_schema, include_raw=include_raw)