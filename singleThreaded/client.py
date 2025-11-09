import socket

def run_client():
    host = 'localhost'
    port = 8090

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host,port))

        message = f"Hello word from socket {s.getsockname()}"
        s.sendall(message.encode('utf-8'))

        #response recive upto 1024 byte
        data= s.recv(1024).decode('utf-8')
        print("Recived from server:",data)


if __name__ =="__main__":
    run_client()
