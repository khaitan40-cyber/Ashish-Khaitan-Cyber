import re

url = input("Enter URL to analyze: ")

suspicious_patterns = [
    r"login",
    r"verify",
    r"update",
    r"secure",
    r"account",
    r"bank"
]

print("\n[+] Phishing Heuristic Check\n")

score = 0
for pattern in suspicious_patterns:
    if re.search(pattern, url.lower()):
        print(f"[!] Suspicious keyword detected: {pattern}")
        score += 1

if score >= 2:
    print("\n[HIGH RISK] URL may be phishing")
elif score == 1:
    print("\n[MEDIUM RISK] Manual review recommended")
else:
    print("\n[LOW RISK] No obvious phishing indicators")
