# app/utils/tools.py
def calculate_math(expression: str):
    """数学计算工具，模拟Agent调用外部工具"""
    try:
        result = eval(expression)
        return f"计算结果：{expression} = {result}"
    except Exception as e:
        return f"计算失败：{str(e)}"

def get_current_time():
    """获取当前时间工具"""
    from datetime import datetime
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"当前时间：{now}"