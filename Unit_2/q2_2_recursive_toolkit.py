# Name: <Ayush kumar> | Roll No: <RU-25-10343> | Unit: 2 | Question: 2.2
ops = 0  # global counter of operations executed

def tick():
    global ops
    ops += 1

def fib(n):
    tick()
    return n if n < 2 else fib(n - 1) + fib(n - 2)

def fact(n):
    tick()
    return 1 if n <= 1 else n * fact(n - 1)

def rsum(lst):
    tick()
    return 0 if not lst else lst[0] + rsum(lst[1:])

def bsearch(lst, target, lo=0, hi=None):
    tick()
    if hi is None:
        hi = len(lst) - 1
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if lst[mid] == target:
        return mid
    return bsearch(lst, target, lo, mid - 1) if target < lst[mid] else bsearch(lst, target, mid + 1, hi)

def greet(name, greeting="Hello", punct="!"):  # default arguments
    tick()
    return f"{greeting}, {name}{punct}"

def scope_demo():
    local_var = "I am local"
    return local_var, ops  # reads the global

def pipeline(data, discount=0.1):
    clean = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    discounted = list(map(lambda x: round(x * (1 - discount), 2), clean))
    squared = list(map(lambda x: x ** 2, evens))
    return clean, evens, discounted, squared

while True:
    print("\n1.Fibonacci 2.Factorial 3.List sum 4.Binary search 5.Args demo 6.Scope demo 7.Pipeline 0.Exit")
    ch = input("Choice: ")
    try:
        if ch == "1":
            n = int(input("n: "))
            if not 0 <= n <= 30:
                raise ValueError("n must be 0 to 30")
            print("Fibonacci:", fib(n))
        elif ch == "2":
            n = int(input("n: "))
            if not 0 <= n <= 500:
                raise ValueError("n must be 0 to 500")
            print("Factorial:", fact(n))
        elif ch == "3":
            print("Sum:", rsum(list(map(int, input("Numbers: ").split()))))
        elif ch == "4":
            lst = sorted(map(int, input("Numbers: ").split()))
            print("Sorted:", lst, "| index:", bsearch(lst, int(input("Target: "))))
        elif ch == "5":
            print(greet("Asha"))
            print(greet("Ravi", greeting="Welcome"))
            print(greet(punct="?", name="Meera"))
        elif ch == "6":
            print("Local/global ops:", scope_demo())
        elif ch == "7":
            data = list(map(int, input("Numbers (negatives allowed): ").split()))
            c, e, d, s = pipeline(data)
            print("Cleaned:", c, "\nEvens:", e, "\nDiscounted:", d, "\nSquared evens:", s)
        elif ch == "0":
            print("Total operations executed:", ops)
            break
        else:
            print("Invalid choice")
    except (ValueError, RecursionError) as e:
        print("Error:", e)
