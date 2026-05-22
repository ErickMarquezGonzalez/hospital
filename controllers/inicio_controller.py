from PyQt6 import QtWidgets, uic
from PyQt6.QtCore import pyqtSignal
from conexion import Conexion

class InicioController:
    def __init__(self, window, model):
        self.window = window
        self.model = model
        self.conexion = Conexion()
        self.conexion.conectar()
        
        self.window.btn_pacientes.clicked.connect(self.handle_pacientes)
        self.window.btn_consultas.clicked.connect(self.handle_consultas)
        self.window.btn_historial.clicked.connect(self.handle_historial)
        self.window.btn_configuracion.clicked.connect(self.handle_configuracion)
        self.window.btn_salir.clicked.connect(self.handle_salir)
        self.window.btn_nuevo_paciente.clicked.connect(self.handle_nuevo_paciente)
        self.window.btn_nueva_consulta.clicked.connect(self.handle_nueva_consulta)
        self.window.btn_ver_todas_consultas.clicked.connect(self.handle_ver_consultas)
        
        self.cargar_datos()
    
    def cargar_datos(self):
        sql_pacientes = "SELECT COUNT(*) FROM pacientes"
        resultado = self.conexion.seleccionar(sql_pacientes)
        self.window.label_12.setText(str(resultado[0][0]))
        
        sql_consultas = "SELECT COUNT(*) FROM consultas"
        resultado = self.conexion.seleccionar(sql_consultas)
        self.window.label_15.setText(str(resultado[0][0]))
        
        sql_urgencias = "SELECT COUNT(*) FROM pacientes WHERE estado = 'Critico'"
        resultado = self.conexion.seleccionar(sql_urgencias)
        self.window.label_18.setText(str(resultado[0][0]))
        
        sql_altas = "SELECT COUNT(*) FROM pacientes WHERE estado = 'Activo'"
        resultado = self.conexion.seleccionar(sql_altas)
        self.window.label_21.setText(str(resultado[0][0]))
        
        self.cargar_consultas_hoy()
        self.cargar_ultimos_pacientes()
    
    def cargar_consultas_hoy(self):
        sql = """SELECT c.fecha, c.hora, p.nombre, c.tipo 
                 FROM consultas c 
                 JOIN pacientes p ON c.paciente_id = p.id 
                 ORDER BY c.id DESC LIMIT 3"""
        resultados = self.conexion.seleccionar(sql)
        
        filas = [
            (self.window.label_24, self.window.label_26, self.window.label_27, self.window.label_28),
            (self.window.label_29, self.window.label_31, self.window.label_32, self.window.label_33),
            (self.window.label_34, self.window.label_36, self.window.label_37, self.window.label_38),
        ]
        
        for i, fila in enumerate(filas):
            if i < len(resultados):
                c = resultados[i]
                fila[0].setText(str(c[1]))
                fila[1].setText(str(c[2]))
                fila[2].setText(str(c[3]))
                fila[3].setText("En curso")
            else:
                fila[0].setText("")
                fila[1].setText("")
                fila[2].setText("")
                fila[3].setText("")
    
    def cargar_ultimos_pacientes(self):
        sql = "SELECT nombre, area, estado FROM pacientes ORDER BY id DESC LIMIT 3"
        resultados = self.conexion.seleccionar(sql)
        
        filas = [
            (self.window.label_42, self.window.label_43, self.window.label_44),
            (self.window.label_46, self.window.label_47, self.window.label_48),
            (self.window.label_50, self.window.label_51, self.window.label_52),
        ]
        
        for i, fila in enumerate(filas):
            if i < len(resultados):
                p = resultados[i]
                fila[0].setText(str(p[0]))
                fila[1].setText(f"{p[1]}  •  Estado: {p[2]}")
                fila[2].setText(str(p[2]))
            else:
                fila[0].setText("")
                fila[1].setText("")
                fila[2].setText("")
    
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
        from PyQt6.QtWidgets import QDialog
        dialog = QDialog()
        uic.loadUi("./views/nuevo_paciente.ui", dialog)
        from controllers.nuevo_paciente_controller import NuevoPacienteController
        ctrl = NuevoPacienteController(dialog, self.model)
        dialog.exec()
        self.cargar_datos()
    
    def handle_nueva_consulta(self):
        self.window.nueva_consulta_signal.emit()
    
    def handle_ver_consultas(self):
        self.window.ver_consultas_signal.emit()
