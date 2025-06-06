#creando listas _ lista de Coches e imprimo el resultado
Coches = ["Pagani Zonda R", "Chevrolet Camaro ", "BMW M3 GTR", "Audi R8 GT Spyder","Lamboghini Gallardo"]

print("la lista de choches:",Coches)

# listas de numeros
lista_de_numeros = [37, 26, 18, 15, 25]
print("lista de numeos: ", lista_de_numeros)

#lista mixta (int _ str)
lista_mixta = [317,"Pagani Zonda R", 175, "Chevrolet Camaro", 195, "BMW M3 GTR"]
print("lista mixta:  ",lista_mixta)

#listas vacias
lista_vacia = []
print("lista vacia:  ",lista_vacia)
#Operador troceado o slicing entre la posicion 0 y la 2
print("imprimo solo Pagani Zonda R: ", Coches[0:3])

print("imprimo entre la posicion 3 en adelante", Coches[2:])

num1 = [1,2,3,4]
num2 =[5,6,7,8]
unir_listas = num1+num2
duplicar_lidtsnum2 = num2*2
print("lista duplicada de num2: ", num2*2)
print("las listas unidas num1 y num2 es:  ",num1+num2)

#verificas i el numero 6 esta en la lista num1
print("en la lista num1 esta el numero 6: ", 6 in num1)

#verifica la longitud de elementos en num2
print("la longitud de mi lista num2 es : ",len(num2))

#funcion sum() suma todos los elementos de mi lista
print("la suma de los elementos num1 es: ",sum(num1))

#funcion min() nos desuelve el numero menor de una lista
print("mi numero menor es: ", min(num2))

#funcion max() nos devuelve el numero mayor de la lista
print("mi numero mayor es: ",max(num2))


Coches = ["Pagani Zonda R", "Chevrolet Camaro ", "BMW M3 GTR", "Audi R8 GT Spyder","Lamboghini Gallardo"]
#Agrega un nuevo Coche a la lista 
Coches.append("Lexus LFA")
print("la lista agrega a un nuevo coche: ",Coches)

#Vacia la lista 
Coches.clear()
print("lista de Coches vacias: ", Coches)