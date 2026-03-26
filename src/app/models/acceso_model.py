from flask.cli import F

from app.database.connection import get_connection
import mysql.connector

def existe_usuario_por_correo(correo: str) -> bool:
    try:
        connection = get_connection()
        cursor = connection.cursor()
        
        query = "SELECT COUNT(*) FROM usuarios WHERE correo = %s"
        cursor.execute(query, (correo)) 
        resultado = cursor.fetchonc()[0]
        
        cursor.close()
        connection.close()
        return resultado > 0
    
    except mysql.connector.Error as e:
        print(f"Error al consultar usuario: {e}")
        return False


def registrar_usuario(nombre: str, correo: str, clave: str, rol: str = "empleado") -> tuple[bool, str]:
    try: 
         connection = get_connection()
         cursor = connection.cursor()
         
         query ="""INSERT INTO usuarios (nombre, correo, clave, rol, estado) VALUES (%s, %s, %s, %s, %s)"""
         cursor.execute(query, (nombre, correo, clave, rol, True))
         connection.commit()
         cursor.close()
         connection.close()
         return True, "Usuarioregistrado correctamente"
    
    except mysql.connector.Error as e:
        print(f"Error al registrar usuario: {e}")
        return False, f"Error de base de datos: {e}"


