def Calcular_precio(lineas, horas):
    costo = (lineas/horas) * 20.000
    precio= costo + (costo*0.10)
    return costo, precio

#Primer programa 
c1, p1 = Calcular_precio(183, 45)
# Segundo programa
c2, p2 = Calcular_precio (629, 50)
#Tercer programa (N, X deben pedirse al usuario)
N = int(input("ingrese linea de codigo del tercer programa: "))
X = int(input("ingrese horas del tercer programa: "))
c3, p3 = Calcular_precio(N,X)

# El mas caro
precios =[p1. p2, p3]
mayor = max(precios)
print("El programa mas caro cueta:", mayor )

