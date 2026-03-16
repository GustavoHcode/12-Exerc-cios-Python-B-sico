import random

numero_aleatorio = random.randint(1, 1000)
contador = 0 
while True:
    
    contador += 1
    numero = int(input("Tente advinhar o numero :"))
    if numero == numero_aleatorio:
        print("Acertouuu!!!")
        print(f"Voce levou {contador} tentativas")
        break
    elif numero > numero_aleatorio:
        print("Um pouco menos")
    elif numero < numero_aleatorio:
        print("Um pouco mais")
