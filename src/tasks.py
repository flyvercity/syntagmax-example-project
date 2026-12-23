# [< id=SRC-TASK-001 parent=ARCH-TASK-001 >>>
"""Task and list repository. The Inbox list cannot be renamed or deleted."""
INBOX = "Inbox"
PRIORITIES = ("High", "Normal", "Low")


class TaskRepository:
    def __init__(self):
        self.lists = {INBOX: []}

    def create_list(self, name):
        if name in self.lists:
            raise ValueError(f"list already exists: {name}")
        self.lists[name] = []

    def rename_list(self, old, new):
        if old == INBOX:
            raise ValueError("the Inbox list cannot be renamed")
        if new in self.lists:
            raise ValueError(f"list already exists: {new}")
        self.lists[new] = self.lists.pop(old)

    def delete_list(self, name, move_to_inbox=True):
        if name == INBOX:
            raise ValueError("the Inbox list cannot be deleted")
        tasks = self.lists.pop(name)
        if move_to_inbox:
            self.lists[INBOX].extend(tasks)

    def create_task(self, list_name, title, priority="Normal"):
        if priority not in PRIORITIES:
            raise ValueError(f"priority must be one of {PRIORITIES}")
        task = {"title": title, "priority": priority, "archived": False, "parent_id": None}
        self.lists[list_name].append(task)
        return task

    def complete(self, task):
        task["archived"] = True

    def restore(self, task):
        task["archived"] = False


# >]
