import mysql.connector
from mysql.connector import Error

class Conexion:
    def __init__(self):
        self.config={
            "host":'localhost',
            "user":"root",
            "password":"",
            "db":"hospital_db"
        }
        self.conexion=None
        self.cursor=None
    
    def conectar(self):
        try:
            self.conexion=mysql.connector.connect(**self.config)
            if self.conexion.is_connected():
                print("Conexion conectada")
                self.cursor = self.conexion.cursor()
        except Error as e:
            print(f"ERROR: {e}")
    #sirve para insertar modificar o eliminar
    def insertar(self,sql,valores):
        self.cursor.execute(sql,valores)
        self.conexion.commit()
    #sirve para seleccionar bonito
    def seleccionar(self,sql):
        self.cursor.execute(sql)
        resultado=self.cursor.fetchall()
        return resultado
    #sirve para seleccionar con parametros
    def seleccionar_param(self,sql,valores):
        self.cursor.execute(sql,valores)
        resultado=self.cursor.fetchall()
        return resultado
