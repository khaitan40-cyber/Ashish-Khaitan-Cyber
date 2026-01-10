import socket

target = input("Enter target IP or domain: ")
ports = [21, 22, 23, 25, 80, 443, 3306, 8080]

print(f"\n[+] Scanning {target}\n")

for port in ports:
    try:
        sock = socket.socket()
        sock.settimeout(1)
        sock.connect((target, port))
        print(f"[OPEN] Port {port}")
        try:
            sock.send(b"HEAD / HTTP/1.0\r\n\r\n")
            banner = sock.recv(1024).decode().strip()
            print(f"       Banner: {banner}")
        except:
            pass
        sock.close()
    except:
        pass

print("\n[+] Scan finished")
