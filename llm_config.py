import os
import streamlit as st
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


def get_config_value(key, default=None):
    """
    优先从 Streamlit secrets 读取；
    如果没有，再从 .env / 环境变量读取。
    """
    try:
        if key in st.secrets:
            return st.secrets[key]
    except Exception:
        pass

    return os.getenv(key, default)


def create_llm():
    load_dotenv(override=True)

    api_key = get_config_value("DEEPSEEK_API_KEY")
    base_url = get_config_value("DEEPSEEK_API_BASE", "https://api.deepseek.com")
    model = get_config_value("MODEL", "deepseek-chat")

    if not api_key:
        raise ValueError("请配置 DEEPSEEK_API_KEY")

    api_key = api_key.strip()

    if "你的" in api_key or "这里" in api_key or "your_api_key_here" in api_key:
        raise ValueError("DEEPSEEK_API_KEY 还是占位内容，请填写真实 API Key")

    try:
        api_key.encode("ascii")
    except UnicodeEncodeError:
        raise ValueError("DEEPSEEK_API_KEY 不能包含中文或非英文字符，请检查 Streamlit Secrets")

    if not api_key.startswith("sk-"):
        raise ValueError("DEEPSEEK_API_KEY 格式可能不正确，通常应以 sk- 开头")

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