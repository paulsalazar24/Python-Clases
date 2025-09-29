# Las variables son fundamentales para cualquier lenguaje de programación,
# y en Python se usan para almacenar datos en memoria.
# Python es un lenguaje de tipado dinámico y tipado fuerte, lo que significa que el tipo de dato se determina en tiempo de ejecución
# y que no realiza conversiones automáticas entre tipos incompatibles.



# Asignar una variable
# Para asignar una variable en Python,
# basta con usar el operador =. Por ejemplo:

my_name = "Paul"
print(my_name)
 
age = 28
print(age)

# Puedes cambiar el valor de una variable asignándole un nuevo dato:

age = 39
print(age)


# Tipado dinámico y fuerte
# En Python, no necesitas declarar explícitamente el tipo de una variable; 
# el tipo se determina según el valor asignado. 
# Sin embargo, Python no permite operaciones entre tipos incompatibles:

# Ejemplo de tipado dinámico
name = "Paul Neder"
print(type(name))
 
name = 32
print(type(name))


# Ejemplo de tipado fuerte
print(10 + "2")  # Esto generará un error



# Uso de f-strings
# A partir de Python 3.6, se introdujeron las f-strings para facilitar la interpolación de cadenas:
my_name = "paul"
age = 32
 
print(f"Hola {my_name}, tengo {age + 5} años")


# Asignación múltiple
# Python también permite asignar múltiples variables en una sola línea:
name, age, city = "paul", 32, "Huaraz"
print(name, age, city)



# Convenciones de nombres de variables
# Las variables deben seguir ciertas reglas y convenciones para ser válidas y legibles:
# Ejemplo de convenciones de nombres
mi_nombre_de_variable = "ok"  # snake_case
miNombreDeVariable = "no-recomendado"  # camelCase
MiNombreDeVariable = "no-recomendado"  # PascalCase
minombredevariable = "no-recomendado"  # todojunto
 
MI_CONSTANTE = 3.14 # UPPER_CASE -> constantes

# Algunos nombres no son válidos porque utilizan caracteres o palabras reservadas:

# Ejemplo de nombres inválidos
# 123123_variable = "ko"  # Inválido
# mi-variable = "ko"        # Inválido
# mi variable = "ko"        # Inválido
 
# True = False # Inválido


# Aunque Python es un lenguaje de tipado dinámico 
# (no es obligatorio declarar el tipo de una variable), 
# desde la versión 3.5 puedes utilizar anotaciones de tipo (type hints) para indicar el tipo esperado de variables,
# parámetros de funciones y valores de retorno.

# Estas anotaciones no cambian el comportamiento en tiempo de ejecución, pero sí ayudan a:
# Mejorar la legibilidad del código.
# Facilitar el mantenimiento y la colaboración en equipos.
# Permitir el uso de herramientas como linters y analizadores estáticos (por ejemplo, mypy)
# para detectar errores antes de ejecutar el código.


# ¿Qué es un lenguaje de tipado dinámico? Un lenguaje de tipado dinámico es aque
# en el que el tipo de una variable se determina en tiempo de ejecución, es decir, cuando el programa se está ejecutando. Por ejemplo, en Python, el tipo de una variable se determina según el valor asignado,
# y no es necesario declarar explícitamente el tipo de una variable.






