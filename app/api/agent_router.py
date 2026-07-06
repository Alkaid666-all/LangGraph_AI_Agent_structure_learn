# app/api/agent_router.py
from fastapi import APIRouter
from pydantic import BaseModel
from app.service.agent_graph import run_agent

# 创建路由
router = APIRouter()

# 定义前端传参格式
class ChatRequest(BaseModel):
    query: str

# 对话接口
@router.post("/chat")
def chat(req: ChatRequest):
    # 1. 接口只做参数接收，直接调用service层Agent
    answer = run_agent(req.query)
    # 2. 封装统一返回格式
    return {
        "code": 200,
        "msg": "success",
        "data": {
            "reply": answer
        }
    }