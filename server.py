import socket
import threading
from data_storage import TaskStorage



class ToDoServer:
    def __init__(self):
        self.host = 'localhost'
        self.port = 5937

        self.clients = {}
        self.data_storage = TaskStorage()

        print("To-Do List Server")
        print("=" * 40)

    def start(self):
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        try:
            server_socket.bind((self.host, self.port))
            server_socket.listen(5)
            print(f"Server aktivan na {self.host}:{self.port}")

            while True:
                client_socket, client_address = server_socket.accept()
                print(f"[Konekcija] {client_address}")

                thread = threading.Thread(target=self.process_client, args=(client_socket,))
                thread.start()

        except Exception as e:
            print(f"Doslo je do greske na serveru: {e}")
        finally:
            server_socket.close()

    def process_client(self, client_socket):
        nickname = None

        try:
            nickname = client_socket.recv(1024).decode('utf-8').strip()

            self.register_client(nickname, client_socket)

            client_socket.send(f"Pretplaceni ste kao {nickname}!\n".encode('utf-8'))

            while True:
                task = client_socket.recv(1024).decode('utf-8').strip()
                if not task or task.lower() == "exit":
                    break


                self.data_storage.add_task(nickname, task)
                self.share_update(f"[Zadatak] {nickname}: {task}")


        except Exception as e:
            print(f"Doslo je do greske sa klijentom {nickname}: {e}")

        finally:
            if nickname and nickname in self.clients:
                del self.clients[nickname]
                self.share_update(f"{nickname} je napustio listu")
                print(f"{nickname} se odjavio")


            client_socket.close()

    def register_client(self, nickname, client_socket):
        self.clients[nickname] = client_socket
        self.data_storage.register_member(nickname)
        self.data_storage.add_task(nickname, "se pridružio listi zadataka.")
        print(f"Povezan novi korisnik: {nickname}")
        self.share_update(f"{nickname}: se pridruzio listi zadataka.")

    def share_update(self, message):
        inactive = []
        for name, sock in self.clients.items():
            try:
                sock.send((message + "\n").encode('utf-8'))
            except:
                inactive.append(name)

        for name in inactive:
            del self.clients[name]
            print(f"Uklonjen neaktivan: {name}")



if __name__ == "__main__":
    server = ToDoServer()
    server.start()





