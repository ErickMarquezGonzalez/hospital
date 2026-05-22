from PyQt6 import QtWidgets, uic
from conexion import Conexion

class NuevoPacienteController:
    def __init__(self, window, model):
        self.window = window
        self.model = model
        self.conexion = Conexion()
        self.conexion.conectar()
        self.window.btn_guardar.clicked.connect(self.handle_guardar)
    
    def handle_guardar(self):
        nombre = self.window.txt_nombre.text()
        edad = self.window.txt_edad.text()
        area = self.window.cmb_area.currentText()
        estado = self.window.cmb_estado.currentText()
        
        if nombre.strip() == "" or edad.strip() == "":
            QtWidgets.QMessageBox.warning(self.window, "Error", "Llena todos los campos")
            return
        
        sql = "INSERT INTO pacientes (nombre, edad, area, estado) VALUES (%s, %s, %s, %s)"
        valores = (nombre, int(edad), area, estado)
        self.conexion.insertar(sql, valores)
        QtWidgets.QMessageBox.information(self.window, "Exito", "Paciente insertado")
        self.window.accept()
