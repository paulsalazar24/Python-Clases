# Tipos de datos que se evalúan como Booleanos
# En Python, las condicionales combinadas con valores booleanos permiten controlar el flujo del programa en base a si una condición es verdadera o falsa. Aquí exploraremos algunos ejemplos clave.

# Valores como condiciones
# En Python, algunos valores se evalúan automáticamente como True o False en un contexto lógico.

# Números como condiciones
numero = 5
if numero: # True
   print("El número no es cero")
 
numero = 0
if numero: # False
   print("Aquí no entrará nunca")
# Un número es considerado True si es distinto de 0.
#  Si es 0, se evalúa como False.


# Cadenas como condiciones
# Las cadenas no vacías se consideran True, mientras que una cadena vacía ("") se evalúa como False.

# Cadenas como condiciones
nombre = "Juan"
if nombre:
   print("El nombre no es vacío")
 
nombre = ""
if nombre:
    print("El nombre no es vacío")


# Comparación y asignación
# Al comparar valores, obtenemos un booleano (True o False). Este booleano se puede usar en una condición.

# Comparación en condiciones
numero = 3  # asignación
es_el_tres = numero == 3  # comparación
 
if es_el_tres:
    print("El número es 3")
# 