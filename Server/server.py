import socket
import threading

HOST = '127.0.0.1'
PORT = 4000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("--- SERVER STARTED ---")
conn, addr = server.accept()
print("Client connected:", addr,":(")
def receive():
    while True:
        try:
            data = conn.recv(1024)
            if not data:
                break
            msg = data.decode()
            if msg.lower() == "exit":
                print("\nClient left chat :(")
                break
            print("\nClient:", msg)
        except:
            break
threading.Thread(target=receive, daemon=True).start()
while True:
    msg = input("You: ")
    conn.send(msg.encode())
    if msg.lower() == "exit":
        break
conn.close()
server.close()
print("\nServer closed . . .")
