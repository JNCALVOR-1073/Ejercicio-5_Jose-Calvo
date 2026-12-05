# PROBLEMA 5: REGISTRO DE HORAS TRABAJADAS
# Estudiante de Ingenieria de Sistemas - UNAD
# Jose Nicolas Calvo Rodriguez
# Grupo 213022_187 
# Fundamentos Basicos de Programacion - 2026

CANTIDAD = 4
LIMITE = 40
DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]


def calcular_jornada(horas):
    total = sum(horas)
    if total > LIMITE:
        return total, "Sobretiempo"
    return total, "Horario estándar"


def leer_horas(dia):
    while True:
        try:
            horas = float(input(f"Horas del {dia}: "))
            if 0 <= horas <= 24:
                return horas
        except ValueError:
            pass
        print("Ingrese un número entre 0 y 24.")


def main():
    trabajadores = []
    for i in range(CANTIDAD):
        print(f"\nTrabajador {i + 1}")
        nombre = input("Nombre: ").strip()
        while not nombre:
            nombre = input("Nombre obligatorio: ").strip()
        fila = [nombre]
        for dia in DIAS:
            fila.append(leer_horas(dia))
        trabajadores.append(fila)

    print("\nINFORME SEMANAL")
    print(f"{'Trabajador':25} {'Horas':>8}  Clasificación")
    for fila in trabajadores:
        total, clase = calcular_jornada(fila[1:])
        print(f"{fila[0]:25} {total:8.2f}  {clase}")


if __name__ == "__main__":
    main()