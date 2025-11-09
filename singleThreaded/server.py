import socket
from concurrent.futures import ThreadPoolExecutor
class Server:
    def __init__(self, host ='0.0.0.0', port=8010, pool_size=10):
        self.host = host
        self.port = port 
        self.pool = ThreadPoolExecutor(max_workers=pool_size)

    def handle_client(self, client_socket, client_address):
        try:
            message = f"Hello from server {client_address[0]}"
            client_socket.sendall(message.encode('utf-8'))
        except Exception as e:
            print(f"Error handling client {client_address}: {e}")
        finally:
            client_socket.close()

    def start(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
            server_socket.bind((self.host, self.port))
            server_socket.listen()
            server_socket.settimeout(70)
            print(f"Server is listening on port {self.port}")

            while True:
                try:
                    client_socket, client_address = server_socket.accept()
                    self.pool.submit(self.handle_client, client_socket, client_address)
                except socket.timeout:
                    print("Server timed out waiting for clients...")
                except KeyboardInterrupt:
                    print("\nServer shutting down..")
                    break
                except Exception as e:
                    print(f"Server error: {e}")

                #shut down thread pool
                self.pool.shutdown(wait=True)
                print("Thread pool shutdown. Server stopped.")

if __name__ == "__main__":
     server = Server(port=8090, pool_size=10)
     server.start()