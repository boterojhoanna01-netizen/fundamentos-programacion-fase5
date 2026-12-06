"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022)
Problema 1: Evaluación del nivel de compromiso de sesiones en plataforma digital.
"""


def clasificar_compromiso(duracion_seg: int, num_clics: int) -> str:
    """
    Evalúa la duración (en segundos) y el número de clics de una sesión
    y retorna su clasificación: 'Alto', 'Bajo' o 'Medio'.
    """
    if duracion_seg > 180 and num_clics > 8:
        return "Alto"
    elif duracion_seg < 60 or num_clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe_compromiso(matriz_sesiones: list) -> None:
    """
    Recorre la matriz de sesiones e imprime el ID del cliente
    junto con su clasificación final de compromiso.
    """
    print("=" * 45)
    print("INFORME DE COMPROMISO POR SESIÓN DE CLIENTE")
    print("=" * 45)
    print(f"{'ID Cliente':<15} {'Clasificación':<15}")
    print("-" * 45)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15} {clasificacion:<15}")

    print("=" * 45)


def main() -> None:
    # Matriz con 6 sesiones (>= 5 requeridas): [ID_Cliente, Duracion_seg, Clics]
    sesiones_clientes = [
        ["CLI-101", 240, 12],  # Alto (>180s y >8 clics)
        ["CLI-102", 45, 5],     # Bajo (<60s)
        ["CLI-103", 120, 2],    # Bajo (<3 clics)
        ["CLI-104", 150, 6],    # Medio (ni Alto ni Bajo)
        ["CLI-105", 200, 8],    # Medio (duración >180, pero clics no es >8)
        ["CLI-106", 310, 15],   # Alto (>180s y >8 clics)
    ]

    generar_informe_compromiso(sesiones_clientes)


if __name__ == "__main__":
    main()