from flask import Flask, request, jsonify
from flask_cors import CORS

from inferencia import evaluar_respuestas
from recomendaciones import generar_recomendaciones
from models import guardar_evaluacion

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return "API Sistema Experto Diabetes funcionando"

@app.route('/historial', methods=['GET'])
def historial():
    from database import get_connection

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT nombre, edad, genero, puntaje, resultado, fecha
        FROM evaluaciones
        ORDER BY fecha DESC
        LIMIT 50
    """)

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    data = []
    for r in rows:
        data.append({
            "nombre": r[0],
            "edad": r[1],
            "genero": r[2],
            "puntaje": r[3],
            "resultado": r[4],
            "fecha": str(r[5])
        })

    return jsonify(data)

@app.route('/evaluar', methods=['POST'])
def evaluar():
    data = request.json

    resultado = evaluar_respuestas(data)
    recomendaciones = generar_recomendaciones(resultado["nivel"])

    # Guardar en BD
    guardar_evaluacion(data, resultado)

    return jsonify({
        "diagnostico": resultado["nivel"],
        "puntaje": resultado["puntaje"],
        "detalles": resultado["detalles"],
        "recomendaciones": recomendaciones
    })

import os

#if __name__ == '__main__':
#    app.run(debug=True)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5000)))