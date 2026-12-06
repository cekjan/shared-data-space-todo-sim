import socket
import threading

class ToDoClient:
    def __init__(self):
        self.host = 'localhost'
        self.port = 5937
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.nickname = ""

    def connect(self):
        try:
            self.socket.connect((self.host, self.port))
            self.nickname = input("Unesi svoj nadimak: ").strip()
            self.socket.send(self.nickname.encode('utf-8'))

            print("\n --- Dobrodosao u To-Do Shared Listu ---")
            print("Unosi zadatke (ili 'exit' za kraj")

            threading.Thread(target=self.listen_updates, daemon=True).start()

            self.send_tasks()

        except Exception as e:
            print(f"Greska: {e}")
        finally:
            self.socket.close()
    def listen_updates(self):
        while True:
            try:
                update = self.socket.recv(1024).decode('utf-8')
                if update:
                    print(f"\r{update}", end="")
                    print(f"\n{self.nickname} > ", end="", flush=True)
                else:
                    break
            except:
                break

    def send_tasks(self):
        while True:
            task = input(f"{self.nickname} > ").strip()
            if task.lower() == "exit":
                print("Odjava...")
                break
            if task:
                self.socket.send(task.encode('utf-8'))

if __name__ == "__main__":
    client = ToDoClient()
    client.connect()