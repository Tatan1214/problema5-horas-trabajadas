
# Problema 5: Registro de las horas trabajadas de un equipo
# Curso: Fundamentos de Programación
# Estudiante: Jhonatan Fernando Espinel Mahecha

# Matriz con los nombres de los recursos y las horas trabajadas
# Columnas: Nombre, Lunes, Martes, Miércoles, Jueves, Viernes

DATOS_EQUIPO = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Luis", 9, 9, 9, 9, 9],
    ["Marta", 8, 7, 8, 8, 7],
    ["Carlos", 10, 9, 8, 9, 8]
]


def calcular_horas_semanales(recurso):
    """Calcula el total de horas trabajadas por cada recurso."""
    total_horas = 0

    for horas in recurso[1:]:
        total_horas += horas

    return total_horas


def clasificar_jornada(total_horas):
    """Clasifica la jornada según el total de horas semanales."""
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def mostrar_resultados(matriz):
    """Muestra el total de horas y la clasificación de cada recurso."""
    print("\nREGISTRO DE HORAS TRABAJADAS")
    print("-" * 55)

    for recurso in matriz:
        nombre = recurso[0]

        total = calcular_horas_semanales(recurso)

        clasificacion = clasificar_jornada(total)

        print(f"Recurso: {nombre}")
        print(f"Total de horas semanales: {total}")
        print(f"Clasificación: {clasificacion}")
        print("-" * 55)


# Ejecución del programa
mostrar_resultados(DATOS_EQUIPO)
