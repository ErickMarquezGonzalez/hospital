from PyQt6 import QtWidgets, uic
from PyQt6.QtCore import pyqtSignal
from conexion import Conexion

class VerConsultasController:
    def __init__(self, window, model):
        self.window = window
        self.model = model
        self.conexion = Conexion()
        self.conexion.conectar()
        
        self.window.btn_inicio.clicked.connect(self.handle_inicio)
        self.cargar_consultas()
    
    def cargar_consultas(self):
        sql = """SELECT c.id, p.nombre, c.fecha, c.hora, c.tipo, c.diagnostico 
                 FROM consultas c 
                 JOIN pacientes p ON c.paciente_id = p.id 
                 ORDER BY c.id DESC"""
        resultados = self.conexion.seleccionar(sql)
        
        self.window.tableWidget.setRowCount(len(resultados))
        self.window.tableWidget.setColumnCount(6)
        self.window.tableWidget.setHorizontalHeaderLabels(["ID", "Paciente", "Fecha", "Hora", "Tipo", "Diagnostico"])
        
        for i, fila in enumerate(resultados):
            for j, valor in enumerate(fila):
                item = QtWidgets.QTableWidgetItem(str(valor))
                self.window.tableWidget.setItem(i, j, item)
        
        self.window.tableWidget.resizeColumnsToContents()
    
    def handle_inicio(self):
        self.window.inicio_signal.emit()
