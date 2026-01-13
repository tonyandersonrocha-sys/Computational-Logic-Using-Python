from colorama import Fore, Style

def ler_arquivo(nome_arquivo):
    arquivo = open (nome_arquivo, "r")
    conteudo = arquivo.read()
    arquivo.close()
    print (f"{Fore.BLUE} Lendo o arquivo: {nome_arquivo}" + Style.RESET_ALL)
    print (conteudo)

ler_arquivo("cidades.txt")

def escrever_arquivo(nome_arquivo, conteudo):
    arquivo = open(nome_arquivo, "w")
    arquivo.write(conteudo)
    arquivo.close()

def adicionar_arquivo(nome_arquivo, conteudo):
    arquivo = open (nome_arquivo, "a")
    arquivo.write(conteudo)
    arquivo.close()

def ler_linha_arquivo(nome_arquivo):
    print (f"{Fore.BLUE} Lendo o arquivo linha a linha: {nome_arquivo}" + Style.RESET_ALL)
    for linha in open(nome_arquivo, "r"):
        print (f"=> {linha.strip().capitalize()}")


ler_arquivo("cidades.txt")
escrever_arquivo("cidades.txt", "carapicuiba\n")
ler_arquivo("cidades.txt")
adicionar_arquivo("cidades.txt", "sobral\n")
ler_arquivo("cidades.txt")
ler_linha_arquivo("cidades.txt")




