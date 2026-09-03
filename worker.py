import requests
from PyQt6.QtCore import QObject, pyqtSignal

class Worker(QObject):
    finished = pyqtSignal(str)
    def __init__(self, equation):
        super().__init__()
        self.equation = equation

    def solver(self):
        prompt = """You're a calculator. Just get straight to the equation. Don't output the expression before the equals sign.
        User input:"""
        response = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model": "qwen3:4b",
                "messages": [
                    {"role": "user", "content": f"{prompt} {self.equation}"}
                ],
                "stream": False
            }
        )

        result = response.json()["message"]["content"]
        self.finished.emit(result)
