import socket
import time
import threading

PORT = 8080
HOST = socket.gethostbyname(socket.gethostname())
print(f"Server IP address: {HOST}")
print(f"Hostname is:{socket.gethostname()}")
print(f"{socket.getnameinfo((HOST, PORT), 0)}")
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen(5)
    print(f"Listening on port {PORT}...")

    def handle_client(conn, addr):
        print(f"Connection from {addr}")
        with conn:
            while True:
                data = conn.recv(1024)
                if not data:
                    break
                print(f"Received: {data.decode()}")
                conn.sendall(data)

    while True:
        conn, addr = s.accept()
        client_thread = threading.Thread(target=handle_client, args=(conn, addr))
        client_thread.start()