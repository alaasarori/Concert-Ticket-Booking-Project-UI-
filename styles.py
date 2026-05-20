STYLE = """
QWidget {
    background-color: transparent;
    color: white;
    font-family: Segoe UI;
}

QFrame {
    background-color: rgba(12, 15, 30, 235);
    border-radius: 24px;
    border: 1px solid rgba(255, 46, 118, 90);
}

QFrame:hover {
    border: 1px solid #FF2E76;
}

QLabel {
    background: transparent;
    border: none;
}

QPushButton {
    background: qlineargradient(
        x1:0, y1:0, x2:1, y2:0,
        stop:0 #FF006E,
        stop:1 #7B2CFF
    );

    color: white;
    border: none;
    border-radius: 16px;
    padding: 14px;
    font-size: 15px;
    font-weight: bold;
}

QPushButton:hover {
    background: qlineargradient(
        x1:0, y1:0, x2:1, y2:0,
        stop:0 #FF4D9D,
        stop:1 #9D4DFF
    );

    border: 1px solid white;
}

QPushButton#SideButton {
    background-color: transparent;
    text-align: left;
    font-size: 17px;
    padding: 14px;
    border-radius: 14px;
}

QPushButton#SideButton:hover {
    background-color: rgba(255, 46, 118, 60);
    color: #FFB6D2;
}

QPushButton#HomeButton {
    background: qlineargradient(
        x1:0, y1:0, x2:1, y2:0,
        stop:0 #FF006E,
        stop:1 #7B2CFF
    );

    text-align: left;
    font-size: 17px;
    padding: 14px;
    border-radius: 14px;
}

QPushButton#Seat {
    background-color: rgba(20, 18, 40, 240);
    border: 1px solid #7B2CFF;
    border-radius: 10px;
    padding: 11px;
    min-width: 55px;
    color: white;
}

QPushButton#Seat:hover {
    background-color: #FF006E;
    border: 1px solid #FFB6D2;
}

QLineEdit {
    background-color: rgba(12, 15, 30, 235);
    border: 1px solid rgba(255, 46, 118, 100);
    border-radius: 18px;
    padding: 14px;
    font-size: 16px;
    color: white;
}

QLineEdit:focus {
    border: 1px solid #FF2E76;
}

QScrollBar:vertical {
    border: none;
    background: transparent;
    width: 10px;
}

QScrollBar::handle:vertical {
    background: #FF2E76;
    border-radius: 5px;
}

QMessageBox {
    background-color: #0F1222;
}

QMessageBox QLabel {
    color: white;
    font-size: 16px;
}

QMessageBox QPushButton {
    min-width: 100px;
}
"""