# app/service/agent_graph.py
from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from app.model.llm_model import get_llm
from app.utils.tools import calculate_math, get_current_time

# 1. 定义Agent全局状态（流转的数据）
class AgentState(TypedDict):
    user_query: str    # 用户提问
    plan: str          # LLM拆解的任务计划
    tool_result: str   # 工具返回结果
    final_answer: str  # 最终回答

# 2. 节点1：任务规划节点（LLM分析用户需求，判断用什么工具）
def plan_task(state: AgentState):
    llm = get_llm()
    prompt = f"""
    用户问题：{state['user_query']}
    你需要判断：问题需要【数学计算】/【查时间】/【直接回答】
    只输出分类关键词：math / time / normal
    """
    res = llm.invoke(prompt)
    return {"plan": res.content}

# 3. 节点2：工具执行节点
def run_tool(state: AgentState):
    plan = state["plan"]
    query = state["user_query"]
    if plan == "math":
        tool_res = calculate_math(query)
    elif plan == "time":
        tool_res = get_current_time()
    else:
        tool_res = "无需调用工具，直接回答"
    return {"tool_result": tool_res}

# 4. 节点3：生成最终回答
def generate_answer(state: AgentState):
    llm = get_llm()
    # 改动：使用get，无tool_result则返回空字符串
    tool_res = state.get("tool_result", "无需调用工具，直接回答")
    prompt = f"""
    用户提问：{state['user_query']}
    工具返回信息：{tool_res}
    整合信息，自然友好回答用户
    """
    answer = llm.invoke(prompt)
    return {"final_answer": answer.content}

# 5. 定义分支判断：根据plan选择走哪个工具
def route_by_plan(state: AgentState):
    if state["plan"] in ["math", "time"]:
        return "run_tool"
    else:
        return "generate_answer"

# 6. 组装LangGraph工作流，对外暴露运行方法
def build_agent_graph():
    graph = StateGraph(AgentState)
    # 注册所有节点
    graph.add_node("plan_task", plan_task)
    graph.add_node("run_tool", run_tool)
    graph.add_node("generate_answer", generate_answer)

    # 流转逻辑
    graph.add_edge(START, "plan_task")
    graph.add_conditional_edges("plan_task", route_by_plan)
    graph.add_edge("run_tool", "generate_answer")
    graph.add_edge("generate_answer", END)

    # 编译图，返回可调用实例
    return graph.compile()

# 对外暴露统一入口，给API调用
def run_agent(user_query: str):
    graph = build_agent_graph()
    result = graph.invoke({"user_query": user_query})
    return result["final_answer"]