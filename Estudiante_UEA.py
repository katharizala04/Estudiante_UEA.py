class Estudiante:
    """Representa un estudiante universitario y permite gestionar su información y notas."""

    def __init__(self, nombre: str, carrera: str, semestre: int, calificaciones: list[float] | None = None):
        # Atributos de instancia
        self.nombre = nombre
        self.carrera = carrera
        self.semestre = semestre
        self.calificaciones = calificaciones if calificaciones is not None else []

    def mostrar_informacion(self) -> None:
        """Muestra los datos del estudiante y su promedio actual."""
        promedio = self.calcular_promedio()
        print(
            f"Estudiante: {self.nombre} | Carrera: {self.carrera} | "
            f"Semestre: {self.semestre} | Promedio: {promedio:.2f}"
        )

    def agregar_calificacion(self, nota: float) -> None:
        """Agrega una calificación válida (entre 0 y 10) a la lista del estudiante."""
        if 0.0 <= nota <= 10.0:
            self.calificaciones.append(nota)
            print(f"Calificación {nota:.2f} registrada para {self.nombre}.")
        else:
            print(f"Calificación inválida ({nota}) para {self.nombre}. Debe estar entre 0 y 10.")

    def calcular_promedio(self) -> float:
        """Calcula y retorna el promedio de las calificaciones registradas."""
        if not self.calificaciones:
            return 0.0
        return sum(self.calificaciones) / len(self.calificaciones)


def main() -> None:
    # Creación de dos objetos distintos a partir de la clase Estudiante
    estudiante_1 = Estudiante(
        nombre="Katherine Arizala",
        carrera="Tecnologías de la Información",
        semestre=2,
        calificaciones=[9.2, 8.8],
    )
    estudiante_2 = Estudiante(
        nombre="Eder Flores",
        carrera="Tecnologías de la Información",
        semestre=2,
        calificaciones=[8.0, 7.5],
    )

    print("--- Información inicial ---")
    estudiante_1.mostrar_informacion()
    estudiante_2.mostrar_informacion()

    print("\n--- Registro de nuevas calificaciones ---")
    estudiante_1.agregar_calificacion(9.5)
    estudiante_2.agregar_calificacion(8.5)
    estudiante_2.agregar_calificacion(12.0)  # Prueba de validación fuera de rango

    print("\n--- Información actualizada ---")
    estudiante_1.mostrar_informacion()
    estudiante_2.mostrar_informacion()


if __name__ == "__main__":
    main()
    