def calculate(expression: str):
    try:
        answer = eval(expression)
        return str(answer)
    except Exception:
        return "Invalid math expression."