import socket

HOST = '127.0.0.1'
PORT = 4000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("--- SERVER START ---")
conn, addr = server.accept()
print("Client connected by", addr)

data = conn.recv(1024)
msg = data.decode().strip()
print("Client msg:", msg)

if msg.lower() == "exit":
    print("Server closed by command . . .")
else:
    try:
        result = str(eval(msg))
    except:
        result = "Error in expression . . ."

    conn.send(result.encode())

conn.close()
server.close()
print("Server closed . . .")
