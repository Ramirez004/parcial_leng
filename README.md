# Parcial 1

---

## Punto 1 - AFD para movimientos de ajedrez

**Lenguaje Regular:** `[a-zA-Z]+ \s? [Xx] \s? [a-zA-Z]+[0-9]?`

Se implementó un AFD en Python que reconoce movimientos de captura en ajedrez como `kbp X qn` o `bxr`. El autómata recorre la cadena carácter por carácter verificando que haya una pieza origen, seguida de una `X` y una pieza destino. La entrada se lee desde un archivo de texto y se imprime si cada línea es ACEPTA o NO ACEPTA.

**Ejecutar:**
```bash
python3 ajedrez.py
```


---

## Punto 2 - AFD para Identificadores (ID)

**Expresión Regular:** `[A-Za-z][A-Za-z0-9]*`

Se implementó un AFD en Python que reconoce identificadores válidos. El autómata verifica que la cadena empiece con una letra y continúe con letras o dígitos. La entrada se lee desde un archivo de texto con 5 pruebas: 3 que son aceptadas y 2 que son rechazadas.

**Ejecutar:**
```bash
python3 segundo.py
```

**Pruebas:**
| Cadena | Resultado |
|--------|-----------|
| variable | ACEPTA |
| x1 | ACEPTA |
| MiVar2 | ACEPTA |
| 1abc | NO ACEPTA |
| mi var | NO ACEPTA |

---

## Punto 3 - Calculadora con Flex y Bison (Newton-Raphson)

Se escribió una calculadora en C usando Flex para el análisis léxico y Bison para el análisis sintáctico. Flex reconoce el número de entrada y Bison define la gramática que llama a la función `newton()` para calcular la raíz cuadrada. El cálculo usa el método de Newton-Raphson con la fórmula `x_(n+1) = 1/2 * (x + a/x)`. La entrada es un número desde un archivo de texto y la salida se muestra por consola.

**Compilar y ejecutar:**
```bash
bison -d raiz.y
flex raiz.l
gcc raiz.tab.c lex.yy.c metodo_n.c -o raiz -lm
./raiz < entrada.txt
```

**Ejemplo:** entrada `25` → salida `Raiz cuadrada: 5.000000`

---

## Punto 4 - Comparación C vs Haskell (MCD recursivo)

Se comparó el rendimiento entre C como lenguaje imperativo compilado y Haskell como lenguaje declarativo funcional, usando el algoritmo recursivo de Euclides para calcular el MCD de `1836311903` y `1134903170`.

C ejecuta el algoritmo 50,000,000 veces de forma iterativa usando un ciclo `for`, mientras que Haskell lo hace de forma funcional pura con recursión. C terminó en **14.0725 segundos**, mientras que Haskell fue terminado por el sistema operativo (`Terminado (killed)`) debido a que las 500,000,000 iteraciones consumieron demasiados recursos de memoria y tiempo. Esto demuestra que C es significativamente más eficiente para operaciones intensivas.

**Ejecutar C:**
```bash
gcc mcd.c -o mcd
./mcd
```

**Ejecutar Haskell:**
```bash
ghc mcd.hs -o mcd_haskell
./mcd_haskell
```

### Resultado de ejecución:


<img width="711" height="180" alt="Captura desde 2026-03-10 11-17-15" src="https://github.com/user-attachments/assets/eed4e0e2-2eaf-4da6-974e-3542031590a5" />

---

## Punto 5 - ANTLR para serie de Maclaurin de e^x

Se escribió un programa usando ANTLR con Python como lenguaje objetivo para calcular los primeros n términos de la serie de Maclaurin de e^x, cuya fórmula es `e^x = Σ (x^i / i!)`.

La gramática `Maclaurin.g4` define la sintaxis `exp(x, n)` donde `x` es el valor y `n` los términos. ANTLR genera el lexer y parser que validan la entrada, y Python calcula la sumatoria. La entrada viene de un archivo de texto y la salida se muestra por consola.

**Ejecutar:**
```bash
antlr4 -Dlanguage=Python3 Maclaurin.g4
python3 main.py
```

**Ejemplo:** entrada `exp(1, 10)` → salida `Resultado: 2.7182818011463845`
