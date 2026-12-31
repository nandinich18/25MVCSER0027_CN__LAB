import socket

c = socket.socket()
c.connect(("127.0.0.1", 12345))

name = input("Enter domain name: ")
c.send(name.encode())

result = c.recv(1024).decode()
print("Result:", result)

c.close()