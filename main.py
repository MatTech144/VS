import random

caracter = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
longitud = int(input("que tan larga la contraseña"))
contraseña_generada = ""

for i in range(longitud):
    contraseña_generada += random.choice(caracter)

print(contraseña_generada)