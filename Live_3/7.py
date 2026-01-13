# CRUD -> Lista de tarefas
# Função -> def
# Recusividade

import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def exibir_menu():
    print ("Bem-vindo ao gerenciador de tarefas!")
    print ("1 - Adicionar tarefa")
    print ("2 - Listar tarefas")
    print ("3 - Atualizar tarefa")
    print ("4 - Remover tarefa")
    print ("5 - Sair")

def iniciar_sistema():
    exibir_menu()
opção_escolhida = input("Escolha uma opção: ")

print(opção_escolhida)
iniciar_sistema()