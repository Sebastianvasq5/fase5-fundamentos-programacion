# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA - Problema 1
# Estudiante: Sebastián Vasquez Arce


def clasificar_compromiso(duracion, clics):
    """
    Evalúa el nivel de compromiso de una sesión según su duración (segundos)
    y número de clics.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe_sesiones(matriz_sesiones):
    """
    Recorre la matriz de sesiones y muestra el ID de cada cliente
    junto con su clasificación final de compromiso.
    """
    print("=" * 45)
    print("INFORME DE COMPROMISO DE SESIONES")
    print("=" * 45)
    print(f"{'ID CLIENTE':<20} | {'NIVEL DE COMPROMISO':<20}")
    print("-" * 45)

    for sesion in matriz_sesiones:
        # Formato de fila: [ID del Cliente, Duración (s), Número de clics]
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<20} | {nivel:<20}")

    print("=" * 45)


def main():
    # Matriz inicial con 6 sesiones (supera el mínimo de 5 requeridos)
    # Formato: [ID del Cliente, Duración en segundos, Número de clics]
    sesiones = [
        ["CLI-101", 240, 12],  # Alto (duración > 180 y clics > 8)
        ["CLI-102", 45, 5],    # Bajo (duración < 60)
        ["CLI-103", 120, 6],   # Medio (caso intermedio)
        ["CLI-104", 200, 2],   # Bajo (clics < 3)
        ["CLI-105", 190, 9],   # Alto (duración > 180 y clics > 8)
        ["CLI-106", 95, 4],    # Medio (caso intermedio)
    ]

    generar_informe_sesiones(sesiones)


if __name__ == "__main__":
    main()
