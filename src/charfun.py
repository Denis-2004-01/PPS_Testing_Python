r"""
    charfun.py
    Programa que determina si una cadena proporcionada por el usuario es
    palíndroma. Se pregunta por teclado tantas veces como se quiera hasta
    que el usuario escribe la palabra salir.

    Autor. Denis (GitHub: Denis-2004-01)  # Pon aquí tu nombre y apellidos
    Dependencias. unicodedata (biblioteca estándar)
"""
import unicodedata

AUTOR = "Denis Luque Montero (GitHub: Denis-2004-01)"


def esPalindromo(cadena):
    """Devuelve True si cadena es palíndroma, False si no.

    Se ignoran espacios, puntuación, mayúsculas/minúsculas, tildes y
    diéresis. Lanza TypeError si cadena no es un str.
    """
    if not isinstance(cadena, str):
        raise TypeError("esPalindromo necesita una cadena de texto (str).")

    descompuesta = unicodedata.normalize("NFD", cadena)
    sin_marcas = "".join(c for c in descompuesta
                         if not unicodedata.combining(c))

    
    limpia = "".join(c.casefold() for c in sin_marcas if c.isalnum())
    return limpia == limpia[::-1]


def main():
    print(f"Autor: {AUTOR}")
    while True:
        frase = input("Introduce una frase (o escribe 'salir' para terminar): ")
        if frase.strip().lower() == "salir":
            print("Programa finalizado.")
            break
        if esPalindromo(frase):
            print("La frase es palíndroma.")
        else:
            print("La frase no es palíndroma.")


if __name__ == "__main__":
    main()
