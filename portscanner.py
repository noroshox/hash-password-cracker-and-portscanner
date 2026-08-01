import socket
url = input("IP/URL: ")
start_port = int(input("Start port: "))
end_port = int(input("End port: "))
print(f"Scanning {url}...")
for i in range(start_port, end_port + 1):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.05)
    result = s.connect_ex((url, i))
    if result == 0:
        print(f"[+] Port {i} OPEN")
    s.close()
print("Scan complete!")