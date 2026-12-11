import socket, os

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(('127.0.0.1', 65432))
s.listen()
print("TCP Server waiting...")

conn, addr = s.accept()
filename = conn.recv(1024).decode()

if os.path.isfile(filename):
    f = open(filename, 'r')
    content = f.read()
    f.close()
    conn.sendall(content.encode())
else:
    conn.sendall(b"File not found")

conn.close()
s.close()