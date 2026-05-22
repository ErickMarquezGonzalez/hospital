from PyQt6 import QtWidgets, uic
from PyQt6.QtCore import pyqtSignal
from conexion import Conexion

class RegistroConsultasController:
    def __init__(self, window, model):
        self.window = window
        self.model = model
        self.conexion = Conexion()
        self.conexion.conectar()
        
        self.window.btn_inicio.clicked.connect(self.handle_inicio)
        self.window.btn_pacientes.clicked.connect(self.handle_pacientes)
        self.window.btn_historial.clicked.connect(self.handle_historial)
        self.window.btn_configuracion.clicked.connect(self.handle_configuracion)
        self.window.btn_salir.clicked.connect(self.handle_salir)
        self.window.pushButton_12.clicked.connect(self.handle_guardar)
        
        self.cargar_pacientes()
    
    def cargar_pacientes(self):
        sql = "SELECT id, nombre FROM pacientes ORDER BY nombre ASC"
        resultados = self.conexion.seleccionar(sql)
        self.window.cmb_paciente.clear()
        for p in resultados:
            self.window.cmb_paciente.addItem(f"{p[0]} - {p[1]}", p[0])
    
    def handle_guardar(self):
        paciente_id = self.window.cmb_paciente.currentData()
        if paciente_id is None:
            QtWidgets.QMessageBox.warning(self.window, "Error", "Seleccione un paciente")
            return

        fecha = self.window.lineEdit_9.text()
        hora = self.window.lineEdit_10.text()
        tipo = self.window.comboBox_3.currentText()
        expediente = self.window.lineEdit_11.text()
        motivo = self.window.textEdit_5.toPlainText()
        sintomas = self.window.textEdit_6.toPlainText()
        temperatura = self.window.lineEdit_12.text()
        presion = self.window.lineEdit_13.text()
        frec = self.window.lineEdit_14.text()
        peso = self.window.lineEdit_15.text()
        diagnostico = self.window.lineEdit_16.text()
        tratamiento = self.window.textEdit_7.toPlainText()
        medicamentos = self.window.textEdit_8.toPlainText()
        
        sql = """INSERT INTO consultas 
                 (paciente_id, fecha, hora, tipo, expediente, motivo, sintomas, 
                  temperatura, presion, frec_cardiaca, peso, diagnostico, tratamiento, medicamentos) 
                 VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""
        valores = (paciente_id, fecha, hora, tipo, expediente, motivo, sintomas, temperatura, presion, frec, peso, diagnostico, tratamiento, medicamentos)
        self.conexion.insertar(sql, valores)
        QtWidgets.QMessageBox.information(self.window, "Exito", "Consulta guardada")
    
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
