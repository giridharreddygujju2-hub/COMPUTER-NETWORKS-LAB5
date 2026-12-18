
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(('127.0.0.1', 5000))

print("Connected to Echo Server")

while True:
    msg = input("Enter message (exit to quit): ")

    if msg.lower() == "exit":
        break

    client.send(msg.encode())

    data = client.recv(1024).decode()
    print("Echo from Server:", data)

client.close()
