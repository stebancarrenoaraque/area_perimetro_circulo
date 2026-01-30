# Programa para calcular el area y el perimetro de un circulo

# Libreria
import math
# ----------
# Input
# ----------

print ("---------------------------")
print ("area  perimetro del circulo")
print ("---------------------------")


r= input ("digite el valor del radio: ")
r= int(r)

#---------
#processing
#---------
a= math.pi*r**2
p= 2*math.pi


# output
print ("-------------------------------------")
print ("-------------resultado---------------")
print ("-------------------------------------")
print ("el area del circulo es: " + str(a))
print ("el perimetro del circulo es: " +str(p))
print ("-------------------------------------")