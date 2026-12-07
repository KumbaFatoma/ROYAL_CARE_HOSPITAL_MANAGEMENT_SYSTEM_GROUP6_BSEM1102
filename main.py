import sys

from PyQt6.QtWidgets import QApplication

from frontend.windows.main_window import MainWindow
from frontend.styles.theme import RoyalCareTheme


def main():
    app = QApplication(sys.argv)

    # Apply the Royal Care global design theme
    RoyalCareTheme.apply(app)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()