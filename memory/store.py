class MemoryStore:
    def __init__(self):
        self.data = []

    def add_user_message(self, msg):
        self.data.append({"role": "user", "content": msg})

    def add_assistant_message(self, msg):
        self.data.append({"role": "assistant", "content": msg})

    def get_recent(self, k=5):
        return self.data[-k:]
