# app/model/llm_model.py
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

# 加载环境变量
load_dotenv()

def get_llm():
    """统一获取大模型实例，所有业务共用这一个"""
    llm = ChatOpenAI(
        model="glm-4-flash",  # 这里替换成智谱免费模型
        api_key=os.getenv("OPENAI_API_KEY"),
        base_url=os.getenv("OPENAI_BASE_URL"),
        temperature=0
    )
    return llm