

pergunta_1 = int(input("Digite um numero: "))

pergunta_2 = int(input("Qual opção você deseja: \n" \
                       "1: somar \n2: subtrair \n3: multiplicar \n4: dividir"))

def operacao(pergunta_2):
    if pergunta_2 == 1:
        print("Com quanto que vamos somar: ")
    elif pergunta_2 == 2:
        print("Por quanto que vamos subtrair: ")
    elif pergunta_2 == 3:
        print("Por quanto que vamos multiplicar: ") 
    elif pergunta_2 == 4:
        print("Por quanto que vamos dividir: ")
operacao(pergunta_2)
pergunta_3 = int(input(""))

def executar_operacao(pergunta_2, pergunta_3):
      if pergunta_2 == 1:
            resultado = pergunta_1 + pergunta_3
            print(f"A soma de {pergunta_1} + {pergunta_3} = {resultado} ")
      elif pergunta_2 == 2:
            resultado = pergunta_1 - pergunta_3
            print(f"A subtracao de {pergunta_1} - {pergunta_3} = {resultado} ")
      elif pergunta_2 == 3:
            resultado = pergunta_1 * pergunta_3
            print(f"A multiplicacao de {pergunta_1} * {pergunta_3} = {resultado} ")
      elif pergunta_2 == 4:
            resultado = pergunta_1 / pergunta_3
            print(f"A divisao de {pergunta_1} / {pergunta_3} = {resultado} ")


executar_operacao(pergunta_2, pergunta_3)

