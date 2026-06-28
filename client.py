import socket


def client_app():
    host , port = "127.0.0.1" , 5000
    client_socket=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((host,port))
    message = input(" -> ")
    while message.lower().strip() != "bye" :
        client_socket.sendall(message.encode('utf-8'))
        raw=client_socket.recv(1024)
        if not raw:
            break
        try:
            data=raw.decode('utf-8')
        except:
            print("probleme la decodare de la ")
            continue
        print("recive from server: "+data)
        message=input(' -> ')
    client_socket.close()