from config import MAX_HISTORY

user_memory = {}

def get_history(user_id: int):
    return user_memory.get(user_id, [])

def add_message(user_id: int, role: str, content: str):
    history = user_memory.get(user_id, [])
    history.append({"role": role, "content": content})
    if len(history) > MAX_HISTORY:
        history = history[-MAX_HISTORY:]
    user_memory[user_id] = history
