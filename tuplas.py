# las tuplas no se pueden modificar despues de creadas
# las tuplas son inmutables, no se pueden modificar una vez creadas

"""Las listas se crean con [], las tuples con ()"""

tupla = (1,2,3,4,5,) #Crear una tupla 
print("\033[35m Tupla:", tupla, "\033[0m")

#operaciones de las tuplas
print("\033[35m Longitud de la tupla:", len(tupla), "\033[0m") # Imprimir la longitudde la tupla

print("\033[35m Primer elemento de la tupla :", tupla[0], "\033[0m")
#Imprimir el primer elemntode la tupla

print("\033[35m Ultimo elemento de la tupla:", tupla[-1], "\033[0m")

print("\033[35m Buscar elemento de la tupla:", (3 in tupla), "\033[0m")
print("\033[35m Buscar elemento de la tupla:", tupla.index(3), "\033[0m")