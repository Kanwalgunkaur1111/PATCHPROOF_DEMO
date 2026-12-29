class Calculator:
    # BUG 1: Mutable default list shares history across separate Calculator instances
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
        # BUG 2: Missing b == 0 guard (crashes with ZeroDivisionError instead of returning None)
        # BUG 3: Does not round to self.precision
        res = a / b
        return self._record(f"{a} / {b}", res)

    def power(self, base: float, exp: int) -> float:
        # BUG 4: Uses bitwise XOR '^' instead of exponentiation '**'
        res = round(base ^ exp, self.precision)
        return self._record(f"{base} ** {exp}", res)

    def percentage(self, part: float, whole: float):
        if whole == 0:
            return None
        # BUG 5: Missing '* 100' (returns decimal ratio 0.25 instead of 25.0)
        res = round(part / whole, self.precision)
        return self._record(f"{part}% of {whole}", res)

    def factorial(self, n: int) -> int:
        if n < 0:
            raise ValueError("Factorial is undefined for negative numbers")
        # BUG 6: range(1, n) stops at n - 1 instead of n (returns (n-1)! instead of n!)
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
    return Calculator(precision=2).divide(a, b)