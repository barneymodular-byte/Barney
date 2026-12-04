import sys
from PySide6.QtWidgets import (QApplication, QPushButton, QWidget, QMainWindow, QVBoxLayout, QLineEdit, QLabel)
from PySide6.QtCore import QSize, Qt

#prueba de layout en la aplicacion

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Barney-Prueba3?")

        self.label = QLabel()

        self.input = QLineEdit()
        self.input.textChanged.connect(self.label.setText)

        self.boton = QPushButton("Boton")
        self.boton.clicked.connect(self.boton_pulsado)

        layout = QVBoxLayout()
        layout.addWidget(self.input)
        layout.addWidget(self.label)
        layout.addWidget(self.boton)

        container = QWidget()
        container.setLayout(layout)

        self.setCentralWidget(container)
    def boton_pulsado(self):
        self.boton.setText("El boton ha sido pulsado")
        self.boton.setEnabled(False)

        self.setWindowTitle("El boton ha sido pulsado")

app = QApplication(sys.argv)

ventana = MainWindow()
ventana.show()

app.exec()