import random

caracteres = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

longitud = int(input("Ingresa la longitud de la contraseña: "))

pasword = ""

for i in range(longitud):
    simbolo = random.choice(caracteres)
    pasword += simbolo


print("La contarseña genera es:", pasword)



