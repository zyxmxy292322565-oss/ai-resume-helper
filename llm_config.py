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