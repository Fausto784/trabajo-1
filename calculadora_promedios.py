# Calculadora de promedios
def ingresar_calificaciones():
    """
    Solicita al usuario nombres de materias y sus calificaciones (0 a 10).
    Permite finalizar antes de ingresar una materia dejando vacío o escribiendo 'fin'.
    Retorna dos listas paralelas: materias y calificaciones.
    """
    materias = []
    calificaciones = []

    while True:
        materia = input(
            "Ingrese el nombre de la materia (o presione Enter / 'fin' para terminar): "
        ).strip()
        if not materia or materia.lower() in ("fin", "salir"):
            break

        while True:
            entrada = input(f"Ingrese la calificación de {materia} (0 a 10): ").strip()
            try:
                calificacion = float(entrada)
                if 0 <= calificacion <= 10:
                    break
                print("Error: La calificación debe ser un número entre 0 y 10.")
            except ValueError:
                print("Error: Entrada inválida. Debe ingresar un valor numérico.")

        materias.append(materia)
        calificaciones.append(calificacion)

        while True:
            continuar = input("¿Desea ingresar otra materia? (s/n): ").strip().lower()
            if continuar in ("s", "si", "sí", "n", "no"):
                break
            print("Respuesta no válida. Escriba 's' para continuar o 'n' para terminar.")

        if continuar in ("n", "no"):
            break

    return materias, calificaciones


def calcular_promedio(calificaciones):
    """
    Calcula y devuelve el promedio de una lista de calificaciones.
    """
    if not calificaciones:
        return 0.0
    return sum(calificaciones) / len(calificaciones)


def determinar_estado(calificaciones, umbral=5.0):
    """
    Devuelve dos listas con los índices de las materias aprobadas
    y reprobadas según el umbral indicado (por defecto 5.0).
    """
    aprobadas = []
    reprobadas = []

    for i in range(len(calificaciones)):
        if calificaciones[i] >= umbral:
            aprobadas.append(i)
        else:
            reprobadas.append(i)

    return aprobadas, reprobadas


def encontrar_extremos(calificaciones):
    """
    Identifica y devuelve los índices de la calificación más alta
    y la más baja en la lista de calificaciones.
    """
    if not calificaciones:
        return None, None

    indice_max = 0
    indice_min = 0

    for i in range(1, len(calificaciones)):
        if calificaciones[i] > calificaciones[indice_max]:
            indice_max = i
        if calificaciones[i] < calificaciones[indice_min]:
            indice_min = i

    return indice_max, indice_min


def main():
    """
    Función principal que coordina el ingreso de datos, los cálculos
    y la impresión del resumen final.
    """
    print("=== CALCULADORA DE PROMEDIOS ESCOLARES ===\n")
    materias, calificaciones = ingresar_calificaciones()

    if not materias:
        print("\nNo se ingresaron materias para procesar.")
        print("Programa finalizado. ¡Hasta pronto!")
        return

    promedio = calcular_promedio(calificaciones)
    aprobadas, reprobadas = determinar_estado(calificaciones)
    indice_max, indice_min = encontrar_extremos(calificaciones)

    print("\n=== RESUMEN FINAL ===")
    print("\nMaterias y calificaciones:")
    for i in range(len(materias)):
        print(f"- {materias[i]}: {calificaciones[i]:.2f}")

    print(f"\nPromedio general: {promedio:.2f}")

    print("\nMaterias aprobadas:")
    if aprobadas:
        for i in aprobadas:
            print(f"- {materias[i]} ({calificaciones[i]:.2f})")
    else:
        print("- Ninguna")

    print("\nMaterias reprobadas:")
    if reprobadas:
        for i in reprobadas:
            print(f"- {materias[i]} ({calificaciones[i]:.2f})")
    else:
        print("- Ninguna")

    print(f"\nMejor calificación: {materias[indice_max]} ({calificaciones[indice_max]:.2f})")
    print(f"Peor calificación: {materias[indice_min]} ({calificaciones[indice_min]:.2f})")
    print("\nGracias por utilizar la calculadora de promedios. ¡Hasta pronto!")


if __name__ == "__main__":
    main()
