import sys
import os

from PySide6.QtWidgets import *
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt, QTimer

from data import concerts
from styles import STYLE
from background import AnimatedBackground


class ConcertApp(QWidget, AnimatedBackground):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Concert Ticket Booking")
        self.resize(1450, 820)

        self.concerts = concerts
        self.selected_concert = None
        self.selected_seats = []
        self.booked_tickets = []

        self.setup_particles(1450, 820)

        self.timer = QTimer()
        self.timer.timeout.connect(self.animate_background)
        self.timer.start(30)

        self.setStyleSheet(STYLE)

        self.stack = QStackedWidget()
        self.stack.addWidget(self.home_page())
        self.stack.addWidget(self.seat_page())
        self.stack.addWidget(self.tickets_page())
        self.stack.addWidget(self.profile_page())

        layout = QVBoxLayout()
        layout.addWidget(self.stack)
        self.setLayout(layout)

    def animate_background(self):
        self.animate_particles()
        self.update()

    def paintEvent(self, event):
        self.draw_background(event)

    def sidebar(self):
        side = QFrame()
        side.setFixedWidth(200)

        layout = QVBoxLayout(side)
        layout.setContentsMargins(18, 20, 18, 20)
        layout.setSpacing(18)

        logo = QLabel("🎵  Concert\nTicket Booking")
        logo.setStyleSheet("""
            font-size: 20px;
            font-weight: bold;
            color: #FF4D9D;
        """)

        home = QPushButton("🏠  Home")
        home.setObjectName("HomeButton")
        home.clicked.connect(lambda: self.stack.setCurrentIndex(0))

        tickets = QPushButton("🎫  My Tickets")
        tickets.setObjectName("SideButton")
        tickets.clicked.connect(self.open_tickets_page)

        profile = QPushButton("👤  Profile")
        profile.setObjectName("SideButton")
        profile.clicked.connect(lambda: self.stack.setCurrentIndex(3))

        promo = QFrame()
        promo.setFixedHeight(110)

        promo_layout = QVBoxLayout(promo)

        promo_title = QLabel("🎵 LIVE MUSIC")
        promo_title.setStyleSheet("""
            font-size: 18px;
            font-weight: bold;
            color: #FF4D9D;
        """)

        promo_text = QLabel("Feel the energy.\nFeel the lights.")
        promo_text.setStyleSheet("""
            font-size: 14px;
            color: #DDDDDD;
        """)

        promo_layout.addWidget(promo_title)
        promo_layout.addWidget(promo_text)

        layout.addWidget(logo)
        layout.addSpacing(25)
        layout.addWidget(home)
        layout.addWidget(tickets)
        layout.addWidget(profile)
        layout.addStretch()
        layout.addWidget(promo)

        return side

    def load_image(self, label, image_path):
        if os.path.exists(image_path):
            pix = QPixmap(image_path)

            label.setPixmap(
                pix.scaled(
                    label.width(),
                    label.height(),
                    Qt.KeepAspectRatioByExpanding,
                    Qt.SmoothTransformation
                )
            )

        else:
            label.setText("🎤")
            label.setAlignment(Qt.AlignCenter)
            label.setStyleSheet("""
                font-size: 90px;
                background-color: #1B2030;
                border-radius: 20px;
            """)

    def home_page(self):
        page = QWidget()

        main = QHBoxLayout(page)
        main.setContentsMargins(0, 0, 0, 0)

        main.addWidget(self.sidebar())

        content = QVBoxLayout()
        content.setContentsMargins(40, 30, 40, 30)
        content.setSpacing(28)

        top = QHBoxLayout()

        title_box = QVBoxLayout()

        title = QLabel("Find Your Next Concert ✨")

        title.setStyleSheet("""
            font-size: 44px;
            font-weight: bold;
            color: white;
            letter-spacing: 1px;
        """)

        subtitle = QLabel(
            "Discover and book tickets for your favorite artists"
        )

        subtitle.setStyleSheet("""
            font-size: 17px;
            color: #B8B8C8;
        """)

        title_box.addWidget(title)
        title_box.addWidget(subtitle)

        search = QLineEdit()
        search.setPlaceholderText("🔍  Search concerts...")
        search.setFixedWidth(340)
        search.setFixedHeight(55)

        top.addLayout(title_box)
        top.addStretch()
        top.addWidget(search)

        cards = QHBoxLayout()
        cards.setSpacing(28)

        for concert in self.concerts:
            cards.addWidget(self.concert_card(concert))

        content.addLayout(top)
        content.addSpacing(20)
        content.addLayout(cards)
        content.addStretch()

        main.addLayout(content)

        return page

    def concert_card(self, concert):
        card = QFrame()
        card.setFixedSize(410, 500)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(12)

        image = QLabel()
        image.setFixedSize(374, 260)
        image.setAlignment(Qt.AlignCenter)

        self.load_image(image, concert["image"])

        date = QLabel(f"📅  {concert['date']}")
        date.setStyleSheet("""
            font-size: 15px;
            color: #DDDDDD;
        """)

        location = QLabel(f"📍  {concert['location']}")
        location.setStyleSheet("""
            font-size: 15px;
            color: #DDDDDD;
        """)

        artist = QLabel(concert["artist"])

        artist.setStyleSheet("""
            font-size: 34px;
            font-weight: bold;
            color: #FF4D9D;
        """)

        bottom = QHBoxLayout()

        price = QLabel(f"Tickets from ${concert['price']}")

        price.setStyleSheet("""
            font-size: 18px;
            color: white;
        """)

        btn = QPushButton("Book Tickets →")
        btn.setFixedHeight(50)

        btn.clicked.connect(
            lambda checked=False, c=concert: self.open_seats(c)
        )

        bottom.addWidget(price)
        bottom.addStretch()
        bottom.addWidget(btn)

        layout.addWidget(image)
        layout.addWidget(date)
        layout.addWidget(location)
        layout.addWidget(artist)
        layout.addStretch()
        layout.addLayout(bottom)

        return card

    def seat_page(self):
        page = QWidget()

        main = QHBoxLayout(page)
        main.setContentsMargins(0, 0, 0, 0)

        main.addWidget(self.sidebar())

        content = QVBoxLayout()
        content.setContentsMargins(40, 30, 40, 30)

        back = QPushButton("← Back")
        back.setFixedWidth(120)
        back.setFixedHeight(45)

        back.clicked.connect(
            lambda: self.stack.setCurrentIndex(0)
        )

        self.concert_title = QLabel("Choose Concert")

        self.concert_title.setStyleSheet("""
            font-size: 38px;
            font-weight: bold;
            color: #FF4D9D;
        """)

        self.concert_info = QLabel("")

        self.concert_info.setStyleSheet("""
            font-size: 16px;
            color: #CCCCCC;
        """)

        header = QHBoxLayout()

        header.addWidget(back)
        header.addSpacing(20)
        header.addWidget(self.concert_title)
        header.addWidget(self.concert_info)
        header.addStretch()

        stage = QLabel("STAGE")
        stage.setAlignment(Qt.AlignCenter)
        stage.setFixedHeight(70)

        stage.setStyleSheet("""
            background-color: transparent;
            border-bottom: 3px solid #FF2E76;
            color: white;
            font-size: 26px;
            font-weight: bold;
        """)

        seats_layout = QGridLayout()
        seats_layout.setSpacing(14)

        self.seat_buttons = {}
        booked = {"A3", "B6", "D2"}

        for row in range(5):
            row_letter = chr(65 + row)

            row_label = QLabel(row_letter)

            row_label.setStyleSheet("""
                font-size: 18px;
                font-weight: bold;
            """)

            seats_layout.addWidget(row_label, row, 0)

            for col in range(1, 9):
                seat_name = f"{row_letter}{col}"

                seat = QPushButton(seat_name)
                seat.setObjectName("Seat")
                seat.setFixedSize(65, 55)

                if seat_name in booked:
                    seat.setText("×")
                    seat.setEnabled(False)

                    seat.setStyleSheet("""
                        background-color: #333333;
                        color: #AAAAAA;
                        border-radius: 10px;
                    """)

                else:
                    seat.clicked.connect(
                        lambda checked=False, s=seat_name, b=seat:
                        self.toggle_seat(s, b)
                    )

                self.seat_buttons[seat_name] = seat
                seats_layout.addWidget(seat, row, col)

        left = QVBoxLayout()

        left.addLayout(header)
        left.addSpacing(20)
        left.addWidget(stage)
        left.addSpacing(25)
        left.addLayout(seats_layout)
        left.addStretch()

        booking = QFrame()
        booking.setFixedWidth(360)

        booking_layout = QVBoxLayout(booking)
        booking_layout.setContentsMargins(28, 28, 28, 28)
        booking_layout.setSpacing(22)

        booking_title = QLabel("Your Booking")

        booking_title.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            color: #FF4D9D;
        """)

        self.selected_label = QLabel("Selected Seats\nNone")

        self.selected_label.setStyleSheet("""
            font-size: 18px;
            color: #DDDDDD;
        """)

        self.total_label = QLabel("Total Price\n$0")

        self.total_label.setStyleSheet("""
            font-size: 30px;
            font-weight: bold;
            color: #FF4D9D;
        """)

        confirm = QPushButton("Confirm Booking ✓")
        confirm.setFixedHeight(60)

        confirm.clicked.connect(self.confirm_booking)

        booking_layout.addWidget(booking_title)
        booking_layout.addWidget(self.selected_label)
        booking_layout.addStretch()
        booking_layout.addWidget(self.total_label)
        booking_layout.addWidget(confirm)

        row = QHBoxLayout()
        row.addLayout(left)
        row.addSpacing(35)
        row.addWidget(booking)

        content.addLayout(row)

        main.addLayout(content)

        return page

    def tickets_page(self):
        page = QWidget()

        main = QHBoxLayout(page)
        main.setContentsMargins(0, 0, 0, 0)

        main.addWidget(self.sidebar())

        content = QVBoxLayout()
        content.setContentsMargins(40, 35, 40, 35)
        content.setSpacing(20)

        title = QLabel("My Tickets")

        title.setStyleSheet("""
            font-size: 40px;
            font-weight: bold;
            color: #FF4D9D;
        """)

        self.tickets_list = QLabel("No tickets booked yet.")

        self.tickets_list.setStyleSheet("""
            font-size: 22px;
            color: #CCCCCC;
        """)

        content.addWidget(title)
        content.addWidget(self.tickets_list)
        content.addStretch()

        main.addLayout(content)

        return page

    def profile_page(self):
        page = QWidget()

        main = QHBoxLayout(page)
        main.setContentsMargins(0, 0, 0, 0)

        main.addWidget(self.sidebar())

        content = QVBoxLayout()
        content.setContentsMargins(40, 35, 40, 35)

        title = QLabel("Profile")

        title.setStyleSheet("""
            font-size: 40px;
            font-weight: bold;
            color: #FF4D9D;
        """)

        card = QFrame()
        card.setFixedSize(520, 280)

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(28, 28, 28, 28)
        card_layout.setSpacing(18)

        name = QLabel("👤 User: Abdo")
        name.setStyleSheet("font-size: 26px; font-weight: bold;")

        email = QLabel("📧 Email: user@example.com")
        email.setStyleSheet("font-size: 18px; color: #CCCCCC;")

        membership = QLabel("⭐ Membership: VIP")
        membership.setStyleSheet("font-size: 18px; color: #CCCCCC;")

        card_layout.addWidget(name)
        card_layout.addWidget(email)
        card_layout.addWidget(membership)
        card_layout.addStretch()

        content.addWidget(title)
        content.addSpacing(20)
        content.addWidget(card)
        content.addStretch()

        main.addLayout(content)

        return page

    def open_tickets_page(self):
        if not self.booked_tickets:
            self.tickets_list.setText("No tickets booked yet.")

        else:
            text = ""

            for ticket in self.booked_tickets:
                text += (
                    f"🎫 {ticket['artist']}\n"
                    f"Seats: {ticket['seats']}\n"
                    f"Total: ${ticket['total']}\n\n"
                )

            self.tickets_list.setText(text)

        self.stack.setCurrentIndex(2)

    def open_seats(self, concert):
        self.selected_concert = concert
        self.selected_seats = []

        self.concert_title.setText(concert["artist"])

        self.concert_info.setText(
            f"{concert['date']} • "
            f"{concert['location']} • "
            f"${concert['price']} per ticket"
        )

        for name, btn in self.seat_buttons.items():
            if btn.isEnabled():
                btn.setStyleSheet("")

        self.update_booking()

        self.stack.setCurrentIndex(1)

    def toggle_seat(self, seat_name, button):
        if seat_name in self.selected_seats:
            self.selected_seats.remove(seat_name)
            button.setStyleSheet("")

        else:
            self.selected_seats.append(seat_name)

            button.setStyleSheet("""
                background-color: #FF2E76;
                border: 1px solid white;
            """)

        self.update_booking()

    def update_booking(self):
        if not self.selected_concert:
            return

        seats = (
            ", ".join(self.selected_seats)
            if self.selected_seats else "None"
        )

        total = (
            len(self.selected_seats)
            * self.selected_concert["price"]
        )

        self.selected_label.setText(
            f"Selected Seats\n{seats}"
        )

        self.total_label.setText(
            f"Total Price\n${total}"
        )

    def confirm_booking(self):
        if not self.selected_seats:
            QMessageBox.warning(
                self,
                "No Seats",
                "Please select at least one seat."
            )

            return

        total = (
            len(self.selected_seats)
            * self.selected_concert["price"]
        )

        self.booked_tickets.append({
            "artist": self.selected_concert["artist"],
            "seats": ", ".join(self.selected_seats),
            "total": total
        })

        QMessageBox.information(
            self,
            "Booking Confirmed",
            f"Booking Successful!\n\n"
            f"Artist: {self.selected_concert['artist']}\n"
            f"Seats: {', '.join(self.selected_seats)}\n"
            f"Total: ${total}"
        )

        self.open_tickets_page()


app = QApplication(sys.argv)

window = ConcertApp()
window.show()

sys.exit(app.exec())