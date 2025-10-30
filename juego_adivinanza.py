import random
numero_secreto = random.randint(1,100)
cantidad_intentos = 0
cant_max_intentos = 5
adivinado = False

print("Bienvenidos al juego de adivinar el numerito")

while not adivinado:
    if cantidad_intentos >= cant_max_intentos:
        print("¡Game Over!\nNo pudiste adivinar dentro de los 5 intentos.")
        break

    numero = int(input("Introduzca un número del 1 al 99: "))

    if numero == numero_secreto:
        print("Felicitaciones has adivinado el numerito")
        adivinado = True
    elif numero < numero_secreto:
        print("El número es mayor al ingresado")
    else:
        print("El número es menor al ingresado")
    
    cantidad_intentos += 1
