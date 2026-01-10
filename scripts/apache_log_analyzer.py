log_file = input("Enter Apache log file path: ")

suspicious_ips = {}

with open(log_file, "r", errors="ignore") as f:
    for line in f:
        if "404" in line or "401" in line or "403" in line:
            ip = line.split()[0]
            suspicious_ips[ip] = suspicious_ips.get(ip, 0) + 1

print("\n[+] Suspicious IPs (Repeated Errors)\n")

for ip, count in suspicious_ips.items():
    if count >= 5:
        print(f"{ip} -> {count} suspicious requests")
