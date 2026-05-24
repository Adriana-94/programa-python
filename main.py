# Matriz de datos:
# [ID Cliente, Duración (segundos), Eventos Clics]

sesiones = [
    [101, 240, 12],
    [102, 45, 2],
    [103, 120, 5],
    [104, 200, 7],
    [105, 30, 10]
]

def calcular_compromiso(duracion, clics):
    """Clasifica el nivel de compromiso según duración y clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

def generar_informe(matriz):
    print("INFORME DE COMPROMISO DE SESIONES")
    print("--------------------------------")

    for sesion in matriz:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        clasificacion = calcular_compromiso(duracion, clics)
        print(f"Cliente {id_cliente}: {clasificacion}")

# Ejecutar informe
generar_informe(sesiones)
