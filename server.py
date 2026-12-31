import socket

domains = {
    "google.college.local": "192.168.2.1",
    "youtube.college.local": "192.168.2.2",
    "python.college.local": "192.168.2.3",
    "java.college.local": "192.168.2.4",
    "vscode.college.local": "192.168.2.5"
}

s = socket.socket()
s.bind(("127.0.0.1", 12345))
s.listen(1)

print("Server is waiting...")

c, addr = s.accept()

while True:
    name = c.recv(1024).decode()
    if not name:
        break

    if name in domains:
        result = domains[name]
    else:
        result = "Domain not found"

    c.send(result.encode())

c.close()
s.close()