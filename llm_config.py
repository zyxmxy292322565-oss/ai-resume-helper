import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


def create_llm():
    load_dotenv()

    api_key = os.getenv("DEEPSEEK_API_KEY")
    base_url = os.getenv("DEEPSEEK_API_BASE", "https://api.deepseek.com")
    model = os.getenv("MODEL", "deepseek-chat")

    if not api_key:
        raise ValueError("请先在 .env 文件中配置 DEEPSEEK_API_KEY")

    llm = ChatOpenAI(
        model=model,
        api_key=api_key,
        base_url=base_url,
        temperature=0.7,
        extra_body={
            "thinking": {
                "type": "disabled"
            }
        }
    )

    return llm