# Las sentencias condicionales en Python permiten ejecutar 
# bloques de código solo si se cumplen ciertas condiciones.
# Estas son esenciales para tomar decisiones en el flujo del programa.

# Sentencia simple if
# Un bloque if evalúa una condición y ejecuta el código si esta es True.
edad = 18
if edad >= 18:
   print("Eres mayor de edad")
   print("¡Felicidades!")

# Si la condición no se cumple, el bloque no se ejecuta.


# Condicional if-else
# El bloque else se ejecuta si la condición del if no se cumple.

edad = 15
if edad >= 18:
   print("Eres mayor de edad")
else:
   print("Eres menor de edad")



# Condicional if-elif-else
# Cuando hay varias condiciones, usamos elif para evaluarlas en orden.
# El bloque correspondiente al primer True será ejecutado.

nota = 5
 
if nota >= 9:
   print("¡Sobresaliente!")
elif nota >= 7:
   print("Notable")
elif nota >= 5:
   print("¡Aprobado!")
else:
   print("¡No está calificado!")










