# main.py
from fastapi import FastAPI
from app.api.agent_router import router

# 初始化web服务
app = FastAPI(title="小白LangGraph智能体")

# 挂载所有接口
app.include_router(router, prefix="/agent")

# 启动命令入口
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True  # 代码修改自动重启，开发必备
    )