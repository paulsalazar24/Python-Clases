# Condiciones múltiples
# Puedes combinar condiciones usando and, or y not.
import os
os.system("clear")


# Condiciones con and, or
edad = 16
tiene_carnet = True
 
if edad >= 18 and tiene_carnet: #se debe de cumplir cualquiera de los dos
   print("Puedes conducir 🚗")
else:
   print("No puedes conducir 🚔")


if edad >= 18 or tiene_carnet: #puede cumplir cualquiera de los dos
   print("Puedes conducir 🚗")
else:
   print("No puedes conducir 🚔")



# Ejemplo con not

es_fin_de_semana = False
if not es_fin_de_semana:
   print("¡Hay que trabajar!")



# Condicionales anidados
# Los condicionales pueden estar dentro de otros para evaluar múltiples niveles de decisiones.
edad = 20
tiene_dinero = True
 
if edad >= 18:
   if tiene_dinero:
      print("Puedes ir a la discoteca")
   else:
      print("Quédate en casa")
else:
      print("No puedes entrar a la disco")

#condicion anidada 





