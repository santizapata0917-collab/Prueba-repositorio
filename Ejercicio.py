# Analizador de Datos del clima 
temperatura = 22
lluvia_hoy = True
viento_velocidad =15
huedad = 65 
alerta_clima = "moderada"

print ("1. Verficar si es un dia de playa ")
print ("2. Verficar si se necesita paraguas o chaqueta ")
print ("3. Evaluar el estado de la alerta")
print ("4. Evaluar si el viento es peligroso")
print ("5. Verficar si la temperatura esta en el rango ideal")
print ("6. Salir")
print ("======================")

opcion_elegida = input ("Elige una opcion (1-6):")

# 1. dia de playa 
if opcion_elegida == "1":
    if temperatura > 25 and not lluvia_hoy:
        print("¡Es un buen dia de playa!")
    else:
        print("No es un buen dia de playa")
        
# 2. Paraguas o chaqueta
elif opcion_elegida == "2":
    if lluvia_hoy or humedad > 80:
        print("Necesitas paraguas")
    elif temperatura < 15 and viento_velocidad > 20:
        print("Necesitas chaqueta")
    else: 
        print("No necesitas paraguas ni chaqueta")
    
# 3. Estado de alerta
elif opcion_elegida == "3":
    if alerta_clima == "critica":
        print("Estado de emergencia")
    elif alerta_clima == "moderada":
        print("Estado de precaucion")
    else: 
        print("todo despejado")
        
# 4. Viento peligroso
elif opcion_elegida == "4":
    if 20 <= viento_velocidad <=50:
        print("viento fuerte ¡Precaución!")
    elif viento_velocidad > 50:
        print("Viento extremadamente peligroso")
    else:
        print("viento normal")

#  5. Temperatura ideal
elif opcion_elegida == "5":
    if 20 <= temperatura <= 30:
        print("Temperatura en rango ideal")
    else:
        print("Temperatura fuera en rango ideal")

# 6. Salir
elif opcion_elegida == "6":
    print("Saliendo del programa. ¡Hasta pronto!")
    
else: 
    print("Opcion invalida, intenta de nuevo")