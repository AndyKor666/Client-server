import socket
import logging

HOST = '127.0.0.1'
PORT = 4000

logging.basicConfig(
    filename='server.log',
    level=logging.INFO,
    format='%(asctime)s | %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("--- SERVER START ---")
logging.info(">> Server started")
conn, addr = server.accept()
print(">> Client connected by", addr)
logging.info(f">> Client connected: {addr}")

while True:
    data = conn.recv(1024)
    if not data:
        break
    msg = data.decode().strip()
    print(">> Client msg:", msg)
    logging.info(f">> Received: {msg}")

    if msg.lower() == "exit":
        print(">> Server closed by command . . .")
        logging.info(">> Server closed by client command")
        break
    try:
        result = str(eval(msg))
    except Exception as e:
        result = "ERROR in expression . . ."
        logging.error(f">> ERROR while evaluating '{msg}': {e}")

    conn.send(result.encode())
    logging.info(f">> Result sent: {result}")

conn.close()
server.close()
print(">> Server closed . . .")
logging.info(">> Server stopped.")
