import sys
from PyQt6.QtWidgets import QApplication
from gui import VotingMenu


def main() -> None:
    app = QApplication(sys.argv)
    window = VotingMenu()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()