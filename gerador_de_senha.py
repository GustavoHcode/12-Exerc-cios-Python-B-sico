import random 

senha_gerada = ""

alfabeto = "abcdefghijklmnopqstuvwxyz"
numeros = "0123456789"
especiais = "!@#$%&*?"

for i in range(100):
    senha_gerada += random.choice(alfabeto)
    senha_gerada += random.choice(numeros)
    senha_gerada += random.choice(especiais)

print(senha_gerada)

