# Name: <Ayush kumar> | Roll No: <RU-25-10343> | Unit: 2 | Question: 2.3
import math

class NegativeSqrtError(Exception):
    pass

history = []
two_arg = {"add", "sub", "mul", "div", "pow"}
one_arg = {"sqrt", "log", "sin", "cos", "tan"}

def compute(op, a, b=None):
    if op == "add": return a + b
    if op == "sub": return a - b
    if op == "mul": return a * b
    if op == "div": return a / b
    if op == "pow": return math.pow(a, b)
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number")
        return math.sqrt(a)
    if op == "log": return math.log(a)
    if op == "sin": return math.sin(math.radians(a))
    if op == "cos": return math.cos(math.radians(a))
    if op == "tan": return math.tan(math.radians(a))

print("Operations:", *sorted(two_arg | one_arg), "| type quit to exit (trig in degrees)")
while True:
    try:
        op = input("\nOperation: ").strip().lower()
        if op == "quit":
            break
        if op not in two_arg | one_arg:
            raise ValueError("Unknown operation")
        a = float(input("a: "))
        b = float(input("b: ")) if op in two_arg else None
        result = compute(op, a, b)
    except ValueError as e:
        print("ValueError:", e)
    except ZeroDivisionError:
        print("ZeroDivisionError: cannot divide by zero")
    except OverflowError:
        print("OverflowError: result too large")
    except NegativeSqrtError as e:
        print("NegativeSqrtError:", e)
    else:
        history.append({"op": op, "a": a, "b": b, "result": result})
        print("Result:", result)
    finally:
        print(f"[Audit] valid calculations so far: {len(history)}")

print("\nHistory:")
for h in history:
    print(h)
