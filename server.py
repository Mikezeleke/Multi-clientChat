import socket
import threading

clients=[]


def broadcast(username, message, client_sock):
    for client in clients:
        if client != client_sock:
            try:
                client.send(f"{username}: {message}".encode("utf-8"))
            except Exception as e:
                print("Error sending to client:", e)
def handle_clients(client_sock):
    username= client_sock.recv(1024).decode()
    while True:
        try:
            message= client_sock.recv(1024).decode()
            if not message:
                break
            broadcast(username,message,client_sock)
        except Exception as e:
            print("error at",e)

server= socket.socket(socket.AF_INET, socket.SOCK_STREAM)
host="localhost"
port=8085
server.bind((host,port))
server.listen()
print("waiting for connection...")


while True:
    client_sock,client_add= server.accept()
    print("Connected at",client_add)
    clients.append(client_sock)
    server_thread= threading.Thread(target=handle_clients, args=(client_sock,))
    server_thread.start()