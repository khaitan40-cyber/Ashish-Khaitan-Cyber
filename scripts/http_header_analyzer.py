import requests

url = input("Enter URL (https://example.com): ")

security_headers = [
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Strict-Transport-Security",
    "Referrer-Policy"
]

try:
    response = requests.get(url, timeout=5)
    headers = response.headers

    print("\n[+] Security Header Analysis\n")
    for header in security_headers:
        if header in headers:
            print(f"[OK] {header}")
        else:
            print(f"[MISSING] {header}")

except requests.RequestException as e:
    print("Error:", e)
