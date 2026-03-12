from PyQt6 import QtWidgets, uic
from PyQt6.QtCore import pyqtSignal

class RegistroConsultasController:
    def __init__(self, window, model):
        self.window = window
        self.model = model
        self.window.btn_inicio.clicked.connect(self.handle_inicio)
        self.window.btn_pacientes.clicked.connect(self.handle_pacientes)
        self.window.btn_historial.clicked.connect(self.handle_historial)
        self.window.btn_configuracion.clicked.connect(self.handle_configuracion)
        self.window.btn_salir.clicked.connect(self.handle_salir)

    def handle_inicio(self):
        self.window.inicio_signal.emit()

    def handle_pacientes(self):
        self.window.pacientes_signal.emit()

    def handle_historial(self):
        self.window.historial_signal.emit()

    def handle_configuracion(self):
        self.window.configuracion_signal.emit()

    def handle_salir(self):
        self.window.salir_signal.emit()