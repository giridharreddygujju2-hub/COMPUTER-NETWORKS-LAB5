import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(('127.0.0.1', 6000))
server.listen(1)

print("Chat Server is waiting...")

conn, addr = server.accept()
print("Client connected:", addr)

while True:
    msg = conn.recv(1024).decode()

    if not msg or msg.lower() == "exit":
        print("Client disconnected")
        break

    print("Client:", msg)

    reply = input("Server: ")
    conn.send(reply.encode())

    if reply.lower() == "exit":
        break

conn.close()
server.close()
