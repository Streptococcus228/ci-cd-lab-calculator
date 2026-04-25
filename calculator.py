def add(a: float, b: float) -> float:
    """Додавання"""
    return a + b

def subtract(a: float, b: float) -> float:
    """Віднімання"""
    return a - b

def multiply(a: float, b: float) -> float:
    """Множення"""
    return a * b

def divide(a: float, b: float) -> float:
    """Ділення"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b