def save_message(path, message):
    path.write_text(message)

def read_message(path):
    return path.read_text()