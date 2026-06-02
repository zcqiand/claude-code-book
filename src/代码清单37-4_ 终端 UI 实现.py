
import os

class TerminalUI(GameUI):
    """终端 UI：直接使用 stdin/stdout"""

    def display(self, message: str) -> None:
        print(message)

    def get_input(self, prompt: str = "> ") -> str:
        return input(prompt)

    def clear(self) -> None:
        os.system("cls" if os.name == "nt" else "clear")