from antlr4 import *
from MaclaurinLexer import MaclaurinLexer
from MaclaurinParser import MaclaurinParser
import math

# leer archivo
archivo = open("entrada.txt")
entrada = archivo.read()

lexer = MaclaurinLexer(InputStream(entrada))
tokens = CommonTokenStream(lexer)
parser = MaclaurinParser(tokens)

parser.prog()

# sacar los números
entrada = entrada.replace("exp(","").replace(")","")
x,n = entrada.split(",")

x = float(x)
n = int(n)

suma = 0
for i in range(n+1):
    suma += (x**i)/math.factorial(i)

print("Resultado:", suma)
