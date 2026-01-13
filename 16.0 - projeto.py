import os
from colorama import init, Fore, Style
from cidades import ler_cidades

init(autoreset=True)

def limpar_tela():
    os.system('cls' if os.name == "nt" else 'clear')

def pausar():
    input(f"{Fore.GREEN}Pressione Enter para continuar...")

def exibir_menu():
    print(f"{Fore.BLUE}===== MENU =====")
    print(f"{Fore.BLUE}1. Listar cidades")
    print(f"{Fore.BLUE}2. Adicionar cidade")
    print(f"{Fore.BLUE}3. Buscar cidade")
    print(f"{Fore.BLUE}4. Atualizar cidade")
    print(f"{Fore.BLUE}5. Excluir cidade")
    print(f"{Fore.BLUE}6. Sair")
    print("================")

def processar_opcao(opcao):
    if opcao == "1":
        cidades = ler_cidades()
        for cidade in cidades:
            print(f"->{Fore.BLUE}{Style.BRIGHT}{cidade.capitalize()}{Style.RESET_ALL}")

def executar_sistema():
    exibir_menu()
    opcao = input("Digite a opção desejada:")
    limpar_tela()
    processar_opcao(opcao)
    pausar()
    executar_sistema()

executar_sistema()


