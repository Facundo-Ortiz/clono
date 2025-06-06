Datos = {"Nombre": "Yair", "Dni":50158064, "Ciudad": "Buenos Aires"}
print(Datos["Nombre"])

prendas=[{"nombre": "remera", "precio":2500, "tamaños":("s","l","xl","xxl")},
          {"nombre":"zapatillas", "precio":5500, "tamaños":(34,40,42)}]

#mostrar los tamaños de la zapatilla
print(prendas[1]["tamaños"])

#mostrar el 2do tamaño de las zapatillas
print(prendas[1]["tamaños"][1])

print(prendas[0]["precio"])

print(prendas[0]["tamaños"][1])

print(prendas[1]["precio"])