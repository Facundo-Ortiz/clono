año = int(input("ingresar un año: "))

if año % 4== 0 or año % 100 ==0  and año % 400 ==0:
    print(año,"el año  es bisiesto")

else:
    print(año,"el año no es bisiesto")


