DB_LIST = []





    
def deletar_tarefa():
    tarefa_temp = str(input("Diga o nome da tarefa Corretamente: ")).capitalize()
    for tarefa in DB_LIST:
        if tarefa["name_task"] == tarefa_temp:
            DB_LIST.remove(tarefa)
        else:
            print("Digite um nome existente")
            return
        
def listar_tarefa():
    print(DB_LIST)


def logica_choice():
    while True:
        print("LISTA DE TAREFAS")
        print("1- Criar nova tarefa")
        print("2- Deletar Tarefa")
        print("3- Listar Tarefa")
        print("4- Fechar Programa")
        choice_temp = int(input("Digite: "))
    
        if choice_temp == 1:
            criar_tarefa()
    
        elif choice_temp == 2:
            deletar_tarefa()
        elif choice_temp == 3:
            listar_tarefa()
        else: 
            break           
    

def criar_tarefa():
    tarefa_temp = str(input("Diga o nome da tarefa: ")).capitalize()
    DB_LIST.append({"name_task": tarefa_temp})
    logica_choice()
    return tarefa_temp

logica_choice()


