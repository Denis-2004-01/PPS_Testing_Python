"""Tests unitarios (unittest) de la función esPalindromo."""
import importlib
import os
import unittest

# Por defecto se prueba src/charfun.py. Para ver los fallos del código
# original: PRUEBA_ORIGINAL=1 python -m unittest -v
if os.environ.get("PRUEBA_ORIGINAL"):
    esPalindromo = importlib.import_module("original.charfun_original").esPalindromo
else:
    from src.charfun import esPalindromo

AUTOR = "Denis Luque Montero (GitHub: Denis-2004-01)"  # Pon aquí tu nombre y apellidos
print(f"Autor: {AUTOR}", flush=True)


class TestEsPalindromo(unittest.TestCase):
    """Cada test es una tabla de casos (cadena, resultado esperado).

    Para añadir más pruebas basta con añadir una tupla a la lista.
    """

    def comprobar(self, casos):
        for cadena, esperado in casos:
            with self.subTest(cadena=cadena):
                self.assertEqual(esPalindromo(cadena), esperado)

    def test_palabras_palindromas(self):
        self.comprobar([("anilina", True), ("reconocer", True),
                        ("a", True), ("aa", True), ("12321", True)])

    def test_frases_palindromas(self):
        self.comprobar([("Anita lava la tina", True),
                        ("Dábale arroz a la zorra el abad", True),
                        ("A man, a plan, a canal: Panama!", True),
                        ("¿Acaso hubo búhos acá?", True)])

    def test_no_palindromas(self):
        self.comprobar([("Hola", False), ("python", False),
                        ("ab", False), ("12345", False),
                        ("Anita lava la tinta", False)])

    def test_mayusculas_y_minusculas(self):
        self.comprobar([("RaDaR", True), ("ANA", True), ("AnA", True)])

    def test_espacios_y_puntuacion(self):
        self.comprobar([("  a  ", True), ("a b a", True), ("a.,;b-b?a", True),
                        ("¡Ana!", True), ("\ta\nb\tb\na", True)])

    def test_tildes_y_dieresis(self):
        # Los acentos no deben cambiar el resultado.
        self.comprobar([("áa", True), ("Átale, demoníaco Caín, o me delata",
                                                         True),
                        ("ü u", True), ("àbbá", True), ("éa", False)])

    def test_cadena_vacia_o_sin_letras(self):
        # Sin caracteres alfanuméricos se considera palíndroma (cadena vacía).
        self.comprobar([("", True), (" ", True), ("!?¡¿", True)])

    def test_cadenas_muy_largas(self):
        self.comprobar([("ab" * 5000 + "ba" * 5000, True),
                        ("a" * 10000 + "b", False)])

    def test_unicode_no_latino(self):
        self.comprobar([("ñandú údnañ", True), ("ΑΒΑ", True), ("日本日", True)])

    def test_tipos_no_validos(self):
        # Entradas que no son str: debe lanzarse TypeError, no fallar de otra forma.
        for valor in [None, 12321, 1.5, True, ["a", "b", "a"], b"aba", ("a",)]:
            with self.subTest(valor=valor):
                with self.assertRaises(TypeError):
                    esPalindromo(valor)


if __name__ == "__main__":
    unittest.main()
