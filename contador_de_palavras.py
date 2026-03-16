

texto = str(input("Digite seu Texto: ")).lower()

palavras = texto.split()

caracteres = list(texto.replace(" ", ""))

contador_palavras = 0
for palavra in palavras:
    contador_palavras += 1
print(f"Seu texto tem {contador_palavras} palavras")

contador_caracteres = 0
for caractere in caracteres:
    contador_caracteres += 1

print(f"Seu texto tem {contador_caracteres} caracteres")