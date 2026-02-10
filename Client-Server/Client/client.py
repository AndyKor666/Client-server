import socket

HOST = '127.0.0.1'
PORT = 4000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

print("--- CLIENT CONNECTED TO SERVER ---")

while True:
    msg = input(">> Enter math expression (or exit): ")
    client.send(msg.encode())
    print(">> Message sent")

    if msg.lower() == "exit":
        break

    data = client.recv(1024)
    print(">> Result from server:", data.decode())

client.close()
print(">> Client closed.")
