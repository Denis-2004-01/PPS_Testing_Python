# Testing en Python: esPalindromo

**Autor:** Denis (Denis-2004-01)  <!-- Pon aquí tu nombre y apellidos -->

Programa `charfun.py` que pregunta frases al usuario hasta escribir `salir` e indica si son palíndromas, con una suite de tests `unittest`.

## Estructura

```
testing_palindromos/
├── src/
│   ├── __init__.py
│   └── charfun.py          (esPalindromo y programa principal)
├── tests/
│   ├── __init__.py
│   └── test_charfun.py
├── original/
│   └── charfun_original.py (código del enunciado, solo para ver los fallos)
├── .gitignore
├── requirements.txt
└── README.md
```

## Entorno virtual (opcional, no hay dependencias)

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\Activate.ps1
```

## Ejecución

```bash
python src/charfun.py            # programa
python -m unittest -v            # tests sobre la versión corregida
PRUEBA_ORIGINAL=1 python -m unittest -v   # tests sobre el código original (fallan)
```

## Fallos del código original y corrección

| Fallo | Causa | Corrección |
|---|---|---|
| `"áa"` y `"àbbá"` daban `False` | `isalnum()` conserva las tildes, así que `á` ≠ `a` | Normalizar con `unicodedata.normalize("NFD")` y quitar las marcas |
| `esPalindromo(None)` o `12321` lanzaban errores poco claros | No se validaba el tipo | `TypeError` explícito si no es `str` |
| `lower()` poco robusto | No trata bien algunos alfabetos | `casefold()` |
| El programa solo preguntaba una vez y se ejecutaba al importar | Sin bucle ni `if __name__ == "__main__"` | Función `main()` con bucle hasta `salir` |

## Pruebas (capturas)

_Añade aquí tus capturas, con tu nombre visible en la terminal o en la máquina._

## Repositorio

https://github.com/Denis-2004-01/<nombre-del-repositorio>
