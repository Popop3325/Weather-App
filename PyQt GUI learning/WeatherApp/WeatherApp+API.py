import sys
import requests
from PyQt5.QtWidgets import (QApplication, QVBoxLayout, QMainWindow, QLabel, QLineEdit, QPushButton, QWidget, QHBoxLayout, QMessageBox)
import dotenv
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QShortcut
from PyQt5.QtGui import QKeySequence



API_KEY = dotenv.get_key(dotenv.find_dotenv(), 'API')

class WeatherApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Weather App')
        self.setMinimumSize(400, 500)
        self.setStyleSheet("background-color: #83e9f7;")

        central = QWidget()
        self.setCentralWidget(central)

        self.city_label = QLabel('What weather is in:')
        self.city_label.setAlignment(Qt.AlignCenter)

        self.city_input = QLineEdit()
        self.city_input.setPlaceholderText('Enter city name')

        self.city_input.setFixedWidth(300)


        self.button = QPushButton("Search", self)
        self.button.setStyleSheet("font-size: 16px;")
        self.button.setFixedWidth(100)
        self.button.clicked.connect(self.on_click)

        self.label_response = QLabel()
        self.label_response.setAlignment(Qt.AlignCenter)

        self.label_emoji = QLabel()
        self.label_emoji.setAlignment(Qt.AlignCenter)
        self.label_emoji.setObjectName("label_emoji")

        self.label_descr = QLabel()
        self.label_descr.setAlignment(Qt.AlignCenter)
        

        self.setStyleSheet("""
                            QWidget {
                                background-color: #1A1F2E;
                            }
                            QLabel#label_emoji {
                                font-size: 160px;
                            }
                            QLabel {
                                color: #E4ECF7;
                                font-size: 20px;
                                font-weight: 600;
                            }
                            QLineEdit {
                                background-color: #2A3142;
                                border: 1px solid #3E4A63;
                                border-radius: 8px;
                                padding: 8px;
                                font-size: 15px;
                                color: #E4ECF7;
                            }
                           QMessageBox QLabel {
                                color: #E4ECF7;
                                font-size: 16px;
                                font-weight: 500
                            }
                            QLineEdit:focus {
                                border: 1px solid #5B8DEF;
                            }
                            QPushButton {
                                background-color: #5B8DEF;
                                color: white;
                                border: none;
                                border-radius: 8px;
                                padding: 8px 20px;
                                font-size: 15px;
                                font-weight: 600;
                            }
                            QPushButton:hover {
                                background-color: #4A7BD9;
                            }
                            QPushButton:pressed {
                                background-color: #3A69C2;
                            }
                           
                        """)


        input_row = QHBoxLayout()
        input_row.addStretch()
        input_row.addWidget(self.city_input)
        input_row.addWidget(self.button)
        input_row.addStretch()

        self.vbox = QVBoxLayout()
        self.vbox.addWidget(self.city_label)
        self.vbox.addLayout(input_row)
        self.vbox.addStretch()
        self.vbox.addWidget(self.label_response)
        self.vbox.addWidget(self.label_emoji)
        self.vbox.addWidget(self.label_descr)
        self.vbox.addStretch()

        central.setLayout(self.vbox)

        
        QShortcut(QKeySequence(Qt.Key_Return), self).activated.connect(self.on_click)

    def on_click(self):
        city = self.city_input.text().strip()
        if not city:
            QMessageBox.warning(self, "Error", "Put a city")
        if city.isdigit():
            QMessageBox.warning(self, "Error", "Put a real city, not a number")

        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric",
            "lang": "us"
        }

        response = requests.get(url, params=params, timeout=5)
        if response.status_code == 200:
            data = response.json()
        else:
            return
        self.label_response.setText(f"{str(data["main"]["temp"])}℃ in {city.capitalize()}")
        self.label_descr.setText(str(data["weather"][0]["description"]))
        weather_main = data["weather"][0]["main"]

        match weather_main:
            case "Clear":
                self.label_emoji.setText("☀")
            case "Clouds":
                self.label_emoji.setText("☁")
            case "Rain" | "Drizzle":
                self.label_emoji.setText("🌧")
            case "Thunderstorm":
                self.label_emoji.setText("⛈")
            case "Snow":
                self.label_emoji.setText("❄")
            case "Mist" | "Fog" | "Haze" | "Smoke":
                self.label_emoji.setText("🌫")
            case "Dust" | "Sand":
                self.label_emoji.setText("🌪")
            case "Tornado" | "Squall":
                self.label_emoji.setText("🌪")
            case "Ash":
                self.label_emoji.setText("🌋")
            case _:
                self.label_emoji.setText("❓")

        self.city_input.clear()


def main():
    app = QApplication(sys.argv)
    ex = WeatherApp()
    ex.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()