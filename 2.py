def calc(expr):
    try:
        result = eval(expr)
        return result
    except Exception as e:
        return str(e)

expr = "2*5+1"
result = calc(expr)
print(f"Результат вычисления '{expr}' = {result}")
