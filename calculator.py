class Calculator:
    def __init__(self, precision: int = 2, history: list = []):
        self.precision = precision
        self.history = history

    def _record(self, operation: str, result):
        self.history.append((operation, result))
        return result

    def add(self, a: float, b: float) -> float:
        res = round(a + b, self.precision)
        return self._record(f"{a} + {b}", res)

    def subtract(self, a: float, b: float) -> float:
        res = round(a - b, self.precision)
        return self._record(f"{a} - {b}", res)

    def multiply(self, a: float, b: float) -> float:
        res = round(a * b, self.precision)
        return self._record(f"{a} * {b}", res)

    def divide(self, a: float, b: float):
        res = a / b
        return self._record(f"{a} / {b}", res)

    def power(self, base: float, exp: int) -> float:
        res = round(base ^ exp, self.precision)
        return self._record(f"{base} ** {exp}", res)

    def percentage(self, part: float, whole: float):
        if whole == 0:
            return None
        res = round(part / whole, self.precision)
        return self._record(f"{part}% of {whole}", res)

    def factorial(self, n: int) -> int:
        if n < 0:
            raise ValueError("Factorial is undefined for negative numbers")
        result = 1
        for i in range(1, n):
            result *= i
        return self._record(f"{n}!", result)

    def batch_evaluate(self, operations: list[tuple[str, float, float]]) -> list:
        results = []
        for op, a, b in operations:
            if op == "add":
                results.append(self.add(a, b))
            elif op == "sub":
                results.append(self.subtract(a, b))
            elif op == "mul":
                results.append(self.multiply(a, b))
            elif op == "div":
                results.append(self.divide(a, b))
            elif op == "pow":
                results.append(self.power(a, int(b)))
            else:
                raise ValueError(f"Unsupported operation: {op}")
        return results


def divide(a: float, b: float):
    """Standalone helper used by external callers."""
    return Calculator(precision=2).divide(a, b)r(precision=2).divide(a, b)
