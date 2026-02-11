import socket
import threading
import time

HOST = '127.0.0.1'
PORT = 4000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
while True:
    try:
        print("Trying to connect to server . . .")
        client.connect((HOST, PORT))
        break
    except:
        print("ERR . . . Server not available, retry in 1 sec :(")
        time.sleep(1)

print("--- CLIENT CONNECTED TO SERVER ---")
def receive():
    while True:
        try:
            data = client.recv(1024)
            if not data:
                break
            msg = data.decode()
            if msg.lower() == "exit":
                print("\nServer closed chat")
                break
            print("\nServer:", msg)
        except:
            break
threading.Thread(target=receive, daemon=True).start()
while True:
    msg = input("You: ")
    client.send(msg.encode())
    if msg.lower() == "exit":
        break

client.close()
print("\nClient closed . . .")
