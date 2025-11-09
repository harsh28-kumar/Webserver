import socket
import threading

class Server:
    def __init__(self, host='0.0.0.0',port=8010,timeout=70):
        self.host = host
        self.port = port
        self.timeout = timeout


    def handle_client(self, client_socket, client_address):

        try:
            message = f"hello from the server{client_address[0]}"
            client_socket.sendall(message.encode('utf-8'))
        except Exception as e:
            print(f"Error handling client {client_address}:{e}")
        finally:
            client_socket.close()

    def start(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
            server_socket.bind((self.host, self.port))
            server_socket.listen()
            server_socket.settimeout(self.timeout)
            print(f"Server is listening on port {self.port}")

            try:
                while True:
                    try:
                        client_socket, client_adress = server_socket.accept()
                        print(f"Connected to {client_adress}")
                        thread = threading.Thread(
                            target=self.handle_client,
                            args=(client_socket,client_adress)
                        )
                        thread.start()
                    except socket.timeout:
                        print("Server timed out waiting for clients..")
                        break
            except KeyboardInterrupt:
                 print("\nServer shutting down..")
            finally:
                 print("Server stopped.")
if __name__ == "__main__":
  server = Server(port=8010)
  server.start()