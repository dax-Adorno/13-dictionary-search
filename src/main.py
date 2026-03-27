import difflib


DICCIONARIO = {
    "python": "Lenguaje de programación interpretado, versátil y muy usado en automatización, backend y ciencia de datos.",
    "variable": "Espacio en memoria que almacena un valor que puede cambiar durante la ejecución del programa.",
    "funcion": "Bloque de código reutilizable que realiza una tarea específica.",
    "lista": "Estructura de datos ordenada y mutable que puede almacenar múltiples elementos.",
    "diccionario": "Estructura de datos que almacena pares clave-valor.",
    "bucle": "Estructura de control que permite repetir instrucciones varias veces.",
    "clase": "Molde o plantilla para crear objetos en programación orientada a objetos.",
    "objeto": "Instancia de una clase con atributos y métodos.",
    "algoritmo": "Conjunto de pasos definidos para resolver un problema.",
    "debug": "Proceso de encontrar y corregir errores en un programa."
}


def buscar_palabra(termino: str) -> None:
    termino = termino.strip().lower()

    if termino in DICCIONARIO:
        print("\n--- DEFINICIÓN ---")
        print(f"{termino}: {DICCIONARIO[termino]}")
        return

    sugerencias = difflib.get_close_matches(termino, DICCIONARIO.keys(), n=3, cutoff=0.6)

    print("\nLa palabra no fue encontrada.")
    if sugerencias:
        print("Quizás quisiste decir:")
        for sugerencia in sugerencias:
            print(f"- {sugerencia}")


def desea_buscar_otra_vez() -> bool:
    while True:
        respuesta = input("\n¿Deseas buscar otra palabra? (s/n): ").strip().lower()
        if respuesta in ("s", "n"):
            return respuesta == "s"
        print("Entrada inválida. Escribe 's' para sí o 'n' para no.")


def main() -> None:
    print("=" * 45)
    print("        BUSCADOR EN DICCIONARIO")
    print("=" * 45)

    while True:
        termino = input("\nIngresa una palabra para buscar: ").strip()

        if not termino:
            print("Debes ingresar una palabra.")
        else:
            buscar_palabra(termino)

        if not desea_buscar_otra_vez():
            break

    print("\nGracias por usar este proyecto.")
    print("Portfolio: https://dax-adorno.github.io/")


if __name__ == "__main__":
    main()