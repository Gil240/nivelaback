def generar_recomendaciones(nivel):
    if nivel == "Alto riesgo de diabetes tipo 2":
        return [
            "Acudir a un médico lo antes posible",
            "Realizar análisis de glucosa",
            "Reducir consumo de azúcares",
            "Incrementar actividad física"
        ]
    elif nivel == "Riesgo moderado":
        return [
            "Mejorar hábitos alimenticios",
            "Hacer ejercicio regularmente",
            "Monitorear niveles de glucosa"
        ]
    else:
        return [
            "Mantener hábitos saludables",
            "Realizar chequeos periódicos"
        ]