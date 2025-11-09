import socket
import threading

def client_task():
    host = 'localhost'
    port = 8010

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
         s.connect((host,port))

         message = f"Hello from Client {s.getsockname()}"
         s.sendall(message.encode('utf-8'))

         data = s.recv(1024).decode('utf-8')
         print("response from server:",data)

    except ConnectionRefusedError:
       print("Connection refused: Is the server running?")
    except Exception as e:
       print("client error:",e)


def main():
   threads = []

   for i in range(100):
     thread = threading.Thread(target=client_task)
     thread.start()
     threads.append(thread)

   for thread in threads:
      thread.join()


if __name__ == "__main__":
   main()