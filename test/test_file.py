import pytest
from file_utils import save_message, read_message

def test_save_and_read_message(tmp_path): 
    file_path = tmp_path / "message.txt"

    save_message(file_path, "Hello, Dee")

    assert read_message(file_path) == "Hello, Dee"