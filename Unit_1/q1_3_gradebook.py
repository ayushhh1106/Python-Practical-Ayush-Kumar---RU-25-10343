# Name: <Ayush kumar> | Roll No: <RU-25-10343> | Unit: 1 | Question: 1.3
def read_int(prompt, low, high):
    while True:
        try:
            value = int(input(prompt))
            if low <= value <= high:
                return value
        except ValueError:
            pass
        print(f"Enter a whole number from {low} to {high}")

n = read_int("Number of students: ", 1, 1000)
data = []
for _ in range(n):
    roll = read_int("Roll no: ", 1, 10**12)
    name = input("Name: ")
    marks = tuple(read_int(f"  Marks in subject {i + 1} (out of 100): ", 0, 100) for i in range(4))
    data.append((roll, name, marks))
students = tuple(data)  # nested tuple of tuples

def grade(p):
    return "A" if p >= 90 else "B" if p >= 75 else "C" if p >= 60 else "D" if p >= 40 else "F"

results = []
for roll, name, (m1, m2, m3, m4) in students:
    total = m1 + m2 + m3 + m4
    pct = total / 4
    passed_all = all(m >= 40 for m in (m1, m2, m3, m4))
    results.append((roll, name, total, pct, grade(pct), passed_all))

print(f"\n{'Roll':<6}{'Name':<12}{'Total':>6}{'Pct':>8}  Grade")
for roll, name, total, pct, g, _ in results:
    print(f"{roll:<6}{name:<12}{total:>6}{pct:>8.2f}  {g}")

topper = max(results, key=lambda r: r[3])
lowest = min(results, key=lambda r: r[3])
print(f"\nTopper: {topper[1]} ({topper[3]:.2f}%)")
print(f"Lowest scorer: {lowest[1]} ({lowest[3]:.2f}%)")
for i in range(4):
    avg = sum(s[2][i] for s in students) / n
    print(f"Subject {i + 1} average: {avg:.2f}")
print("Passed all subjects:", sum(r[5] for r in results))
ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
print("Ranked names:", ranked)
