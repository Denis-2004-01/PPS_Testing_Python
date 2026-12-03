"""Versión ORIGINAL del enunciado (solo para demostrar los fallos de los tests)."""
import unicodedata


def esPalindromo(cadena):
    cadena_limpia = ''.join(char.lower() for char in cadena if char.isalnum())
    return cadena_limpia == cadena_limpia[::-1]
