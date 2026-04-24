from database import get_connection

def guardar_evaluacion(data, resultado):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO evaluaciones (nombre, edad, genero, puntaje, resultado)
        VALUES (%s, %s, %s, %s, %s)
    """, (
        data.get("nombre"),
        int(data.get("edad", 0)),
        data.get("genero"),
        resultado["puntaje"],
        resultado["nivel"]
    ))

    conn.commit()
    cursor.close()
    conn.close()

def obtener_sintomas():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT clave, nombre, peso FROM sintomas")
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    sintomas = {}
    for clave, nombre, peso in rows:
        sintomas[clave] = {
            "nombre": nombre,
            "peso": peso
        }

    return sintomas