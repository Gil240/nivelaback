from models import obtener_sintomas

def evaluar_respuestas(data):
    sintomas_db = obtener_sintomas()

    puntaje = 0
    detalles = []

    # ---- SÍNTOMAS DINÁMICOS DESDE BD ----
    for clave, info in sintomas_db.items():
        valor = data.get(clave)

        # Reglas generales (puedes hacerlas más complejas)
        if valor == "Siempre" or valor == "Sí":
            puntaje += info["peso"]
            detalles.append(info["nombre"])

    # ---- FACTORES (puedes luego moverlos también a BD si quieres) ----
    if "Elevada" in data.get("cintura", ""):
        puntaje += 2

    if data.get("ejercicio") == "No":
        puntaje += 1

    if data.get("dieta_frutas") == "No todos los días":
        puntaje += 1

    if data.get("presion_medicina") == "Sí":
        puntaje += 2

    if data.get("glucosa_alta") == "Sí":
        puntaje += 3

    if data.get("herencia") == "Padres / Hermanos":
        puntaje += 3
    elif data.get("herencia") == "Abuelos / Tíos":
        puntaje += 1

    # ---- CLASIFICACIÓN ----
    if puntaje >= 10:
        nivel = "Alto riesgo de diabetes tipo 2"
    elif puntaje >= 5:
        nivel = "Riesgo moderado"
    else:
        nivel = "Riesgo bajo"

    return {
        "puntaje": puntaje,
        "nivel": nivel,
        "detalles": detalles
    }