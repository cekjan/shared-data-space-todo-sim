import json
import os
from datetime import datetime



class TaskStorage:
    def __init__(self):
        self.todo_file = "todo_log.json"
        self.members_file = "members.txt"

        if not os.path.exists(self.todo_file):
            with open(self.todo_file, "w") as f:
                json.dump([], f)

    def add_task(self, nickname, task):
        try:
            with open(self.todo_file, "r", encoding='utf-8') as f:
                tasks = json.load(f)

            new_task = {
                "time": datetime.now().strftime("%H:%M:%S"),
                "user": nickname,
                "task": task
            }
            tasks.append(new_task)

            with open(self.todo_file, "w", encoding='utf-8') as f:
                json.dump(tasks, f, indent=2)

            print(f"[Task] Sacuvan: {nickname} - {task}")
            return True
        except Exception as e:
            print(f"Greska pri snimanju zadatka: {e}")
            return False


    def register_member(self, nickname):
        try:
            if not os.path.exists(self.members_file):
                open(self.members_file, "w").close()

            with open(self.members_file, "r", encoding='utf-8') as f:
                members = [line.strip() for line in f if line.strip()]

            if nickname not in members:
                with open(self.members_file, "a", encoding='utf-8') as f:
                    f.write(f" {nickname}\n")
                print(f"[Register] {nickname} dodat.")
        except Exception as e:
            print(f"Greska pri dodavanju clana: {e}")
