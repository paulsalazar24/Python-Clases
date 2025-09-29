# Los booleanos representan valores de verdad: True (verdadero)
#  y False (falso). Son fundamentales para la lógica y 
# el control de flujo en la programación.



# Valores booleanos básicos
# Un valor booleano puede ser solo True o False.

print(True)
print(False)


# Operadores de comparación
# Los operadores de comparación devuelven valores booleanos al evaluar relaciones entre valores.


# Operadores de comparación
print(5 > 3)    # True
print(5 < 3)    # False
print(5 == 5)   # True
print(5 != 3)   # True
print(5 >= 5)   # True
print(5 <= 3)   # False

# Además, se pueden comparar cadenas alfabéticamente.

# Comparación de cadenas
print("manzana" < "pera") # True
print("Hola" == "hola") # False



# Operadores lógicos
# Los operadores lógicos permiten combinar condiciones:

# and: Devuelve True si ambas condiciones son verdaderas.
# or: Devuelve True si al menos una condición es verdadera.
# not: Niega el valor de la condición.

# Operadores lógicos
print(True and True)   # True
print(True and False)  # False
print(True or False)   # True
print(False or False)  # False
print(not True)        # False
print(not False)       # True


# Tablas de verdad
# Operador and
# Tabla de verdad: and

# A     B     A and B
# True  True   True
# True  False  False
# False True   False
# False False  False


# Operador or
# Tabla de verdad: or
# A     B     A or B
# True  True   True
# True  False  True
# False True   True
# False False  False


# Operador not
# Tabla de verdad: not

# A     not A
# True   False
# False  True

