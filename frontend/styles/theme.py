class RoyalCareTheme:
    """
    Central visual theme for Royal Care Hospital Management System.
    """

    # Brand colours
    PRIMARY = "#176B45"
    PRIMARY_DARK = "#105536"
    PRIMARY_LIGHT = "#DCEFE3"

    SECONDARY = "#C5A45B"
    SECONDARY_DARK = "#A8873E"

    BACKGROUND = "#F4F8F5"
    SURFACE = "#FFFFFF"
    SURFACE_ALT = "#EAF3ED"

    TEXT_PRIMARY = "#263238"
    TEXT_SECONDARY = "#52665A"
    TEXT_MUTED = "#84958A"

    BORDER = "#D5E2D9"

    SUCCESS = "#218838"
    WARNING = "#D99A25"
    DANGER = "#C0392B"
    INFO = "#2874A6"

    # Global application stylesheet
    APP_STYLE = """
        QWidget {
            font-family: "Segoe UI", Arial, sans-serif;
            color: #263238;
        }

        QMainWindow {
            background-color: #F4F8F5;
        }

        QWidget#centralWidget {
            background-color: #F4F8F5;
        }

        QLabel {
            color: #263238;
        }

        QLabel#pageTitle {
            color: #176B45;
            font-size: 25px;
            font-weight: bold;
        }

        QLabel#sectionTitle {
            color: #176B45;
            font-size: 17px;
            font-weight: bold;
        }

        QLabel#subtitle {
            color: #52665A;
            font-size: 13px;
        }

        QPushButton {
            background-color: #176B45;
            color: white;
            border: none;
            border-radius: 8px;
            padding: 10px 18px;
            font-size: 13px;
            font-weight: bold;
            min-height: 18px;
        }

        QPushButton:hover {
            background-color: #105536;
        }

        QPushButton:pressed {
            background-color: #0B4028;
        }

        QPushButton:disabled {
            background-color: #B8C8BE;
            color: #F4F8F5;
        }

        QPushButton#secondaryButton {
            background-color: #FFFFFF;
            color: #176B45;
            border: 1px solid #176B45;
        }

        QPushButton#secondaryButton:hover {
            background-color: #DCEFE3;
        }

        QPushButton#dangerButton {
            background-color: #C0392B;
            color: white;
        }

        QPushButton#dangerButton:hover {
            background-color: #922B21;
        }

        QPushButton#goldButton {
            background-color: #C5A45B;
            color: white;
        }

        QPushButton#goldButton:hover {
            background-color: #A8873E;
        }

        QLineEdit,
        QTextEdit,
        QPlainTextEdit,
        QComboBox,
        QDateEdit,
        QDateTimeEdit,
        QSpinBox,
        QDoubleSpinBox {
            background-color: white;
            color: #263238;
            border: 1px solid #D5E2D9;
            border-radius: 7px;
            padding: 9px;
            selection-background-color: #176B45;
            min-height: 20px;
        }

        QLineEdit:focus,
        QTextEdit:focus,
        QPlainTextEdit:focus,
        QComboBox:focus,
        QDateEdit:focus,
        QDateTimeEdit:focus {
            border: 2px solid #176B45;
        }

        QComboBox QAbstractItemView {
            background-color: white;
            color: #263238;
            selection-background-color: #DCEFE3;
            selection-color: #176B45;
            border: 1px solid #D5E2D9;
        }

        QTableWidget,
        QTableView {
            background-color: white;
            alternate-background-color: #EAF3ED;
            color: #263238;
            gridline-color: #D5E2D9;
            border: 1px solid #D5E2D9;
            border-radius: 8px;
            selection-background-color: #DCEFE3;
            selection-color: #105536;
            font-size: 12px;
        }

        QHeaderView::section {
            background-color: #176B45;
            color: white;
            padding: 11px;
            border: none;
            font-weight: bold;
        }

        QTableWidget::item {
            padding: 7px;
        }

        QGroupBox {
            background-color: white;
            border: 1px solid #D5E2D9;
            border-radius: 10px;
            margin-top: 15px;
            padding: 14px;
            font-weight: bold;
            color: #176B45;
        }

        QGroupBox::title {
            subcontrol-origin: margin;
            left: 12px;
            padding: 0 6px;
        }

        QScrollArea {
            background-color: transparent;
            border: none;
        }

        QScrollBar:vertical {
            background-color: #EAF3ED;
            width: 10px;
            margin: 0;
            border-radius: 5px;
        }

        QScrollBar::handle:vertical {
            background-color: #A5BDAE;
            border-radius: 5px;
            min-height: 25px;
        }

        QScrollBar::handle:vertical:hover {
            background-color: #176B45;
        }

        QScrollBar:horizontal {
            background-color: #EAF3ED;
            height: 10px;
            margin: 0;
            border-radius: 5px;
        }

        QScrollBar::handle:horizontal {
            background-color: #A5BDAE;
            border-radius: 5px;
            min-width: 25px;
        }

        QScrollBar::add-line,
        QScrollBar::sub-line {
            width: 0;
            height: 0;
        }

        QToolTip {
            background-color: #105536;
            color: white;
            border: 1px solid #C5A45B;
            padding: 6px;
        }

        QStatusBar {
            background-color: white;
            color: #52665A;
            border-top: 1px solid #D5E2D9;
        }

        QMenuBar {
            background-color: white;
            color: #176B45;
        }

        QMenuBar::item:selected {
            background-color: #DCEFE3;
        }

        QMenu {
            background-color: white;
            color: #263238;
            border: 1px solid #D5E2D9;
        }

        QMenu::item:selected {
            background-color: #DCEFE3;
            color: #176B45;
        }

        QCheckBox,
        QRadioButton {
            color: #263238;
            spacing: 8px;
        }

        QCheckBox::indicator,
        QRadioButton::indicator {
            width: 17px;
            height: 17px;
        }

        QProgressBar {
            background-color: #EAF3ED;
            border: none;
            border-radius: 6px;
            text-align: center;
            color: #176B45;
        }

        QProgressBar::chunk {
            background-color: #176B45;
            border-radius: 6px;
        }
    """

    @staticmethod
    def apply(app):
        """
        Apply the Royal Care theme globally to a QApplication.
        """
        app.setStyle("Fusion")
        app.setStyleSheet(RoyalCareTheme.APP_STYLE)

    @staticmethod
    def window_style():
        """
        Return the standard window background.
        """
        return f"background-color: {RoyalCareTheme.BACKGROUND};"

    @staticmethod
    def primary_button_style():
        """
        Return the standard primary button style.
        """
        return """
            QPushButton {
                background-color: #176B45;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 18px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #105536;
            }
        """

    @staticmethod
    def secondary_button_style():
        """
        Return an outlined secondary button style.
        """
        return """
            QPushButton {
                background-color: white;
                color: #176B45;
                border: 1px solid #176B45;
                border-radius: 8px;
                padding: 10px 18px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #DCEFE3;
            }
        """