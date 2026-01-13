import random
import operacoes
from colorama import Fore, Style

def exibir_menu():
    print("1. Soma")
    print("2. Subtração")
    print("3. Multiplicação")
    print("4. Divisão")
    print("5. Número Aleatório")
    print("0. Sair")

def obter_numeros():
    a = float(input("Digite o primeiro número: "))
    b = float(input("Digite o segundo número: "))
    return [a, b]

while True:
    exibir_menu()

    opcao = input("Escolha uma opção: ")
    if opcao == "0":
        print(f"{Fore.BLUE} Saindo..." + Style.RESET_ALL)
        break

    if (opcao == "1"):
        a, b = obter_numeros()
        resultado = operacoes.soma(a, b)
        print(f"Resultado da soma: {resultado}")
    elif (opcao == "2"):
        a, b = obter_numeros()
        resultado = operacoes.subtracao(a, b)
        print(f"Resultado da subtração: {resultado}")   
    elif (opcao == "3"):
        a, b = obter_numeros()
        resultado = operacoes.multiplicacao(a, b)
        print(f"Resultado da multiplicação: {resultado}")
    elif (opcao == "4"):
        a, b = obter_numeros()
        if b != 0:
            resultado = operacoes.divisao(a, b)
            print(f"Resultado da divisão: {resultado}")
        else:
            print("Erro: Divisão por zero não é permitida.")
    elif opcao == "5":
        a, b = obter_numeros()
        resultado = random.randint(a, b)
        print(f"Número aleatório entre {a} e {b}: {resultado}")
    else:
        print(f"{Fore.RED}Opção inválida. Tente novamente!" + Style.RESET_ALL)