# Name: <Ayush kumar> | Roll No: <RU-25-10343> | Unit: 1 | Question: 1.2
import re

text = input("Enter a paragraph: ")
pwd = input("Enter a password: ")

words = re.findall(r"[A-Za-z']+", text)
sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
print("Words:", len(words), "| Sentences:", len(sentences))

up = sum(c.isupper() for c in text)
lo = sum(c.islower() for c in text)
dg = sum(c.isdigit() for c in text)
sp = text.count(" ")
sym = len(text) - up - lo - dg - sp
print(f"Upper={up} Lower={lo} Digits={dg} Special={sym} Spaces={sp}")

print("Palindrome words:", [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]])
print("Reversed words:", " ".join(w[::-1] for w in words))

def mask(m):
    s = m.group(0)
    if "@" in s:
        user, dom = s.split("@")
        return user[0] + "*" * (len(user) - 1) + "@" + dom
    return "*" * (len(s) - 4) + s[-4:]

print("Masked preview:", re.sub(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+|\b\d{10}\b", mask, text))

rules = [
    len(pwd) >= 10,
    any(c.isupper() for c in pwd) and any(c.islower() for c in pwd),
    any(c.isdigit() for c in pwd),
    any(not c.isalnum() and not c.isspace() for c in pwd),
    " " not in pwd,
]
score = sum(rules)
labels = ["Very weak", "Weak", "Weak", "Fair", "Good", "Strong"]
print(f"Password strength: {score}/5 ({labels[score]})")
