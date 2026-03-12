from PyQt6 import QtWidgets, uic
from PyQt6.QtCore import pyqtSignal

class InicioController:
    def __init__(self, window, model):
        self.window = window
        self.model = model
        self.window.btn_pacientes.clicked.connect(self.handle_pacientes)
        self.window.btn_consultas.clicked.connect(self.handle_consultas)
        self.window.btn_historial.clicked.connect(self.handle_historial)
        self.window.btn_configuracion.clicked.connect(self.handle_configuracion)
        self.window.btn_salir.clicked.connect(self.handle_salir)
        self.window.btn_nuevo_paciente.clicked.connect(self.handle_nuevo_paciente)
        self.window.btn_nueva_consulta.clicked.connect(self.handle_nueva_consulta)

    def handle_pacientes(self):
        self.window.pacientes_signal.emit()

    def handle_consultas(self):
        self.window.consultas_signal.emit()

    def handle_historial(self):
        self.window.historial_signal.emit()

    def handle_configuracion(self):
        self.window.configuracion_signal.emit()

    def handle_salir(self):
        self.window.salir_signal.emit()

    def handle_nuevo_paciente(self):
        self.window.nuevo_paciente_signal.emit()

    def handle_nueva_consulta(self):
        self.window.nueva_consulta_signal.emit()