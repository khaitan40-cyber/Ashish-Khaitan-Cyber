import requests

domain = input("Enter target domain (example.com): ")
subdomains = ["www", "mail", "ftp", "dev", "test", "staging"]

print(f"\n[+] Starting subdomain enumeration for {domain}\n")

for sub in subdomains:
    url = f"http://{sub}.{domain}"
    try:
        response = requests.get(url, timeout=2)
        if response.status_code < 400:
            print(f"[FOUND] {url}")
    except requests.RequestException:
        pass

print("\n[+] Enumeration complete")
