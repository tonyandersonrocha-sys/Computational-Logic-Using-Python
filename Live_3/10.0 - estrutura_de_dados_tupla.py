# Manipulando tuplas - tuple

cores = ("Vermelho", "Verde", "Azul", "Amarelo")

print(f"Meu carro é {cores[2]}")  # Acessa o item na posição 2 da tupla

qtd = len(cores)
print(f"Tenho {qtd} de opções de cores")

cor = input("Digite uma cor")

print (f"Tenho {qtd} de opções de cores")

cor = input ("Digite uma cor: ")
qtd_cor = cores.count (cor) # Conta quantas vezes a cor aparece na tupla
print (f"Temos {qtd_cor} tipo de {cor}")

if cor in cores:
    print (f"A cor {cor} existe na loja")
else:
    print (f"A cor {cor} não existe na loja")
   
aluno = ("Leonid", 10, 5)
nome, nota1, nota2 = aluno
media = (nota1 + nota2) / 2
print (f"O aluno {nome} com a nota {nota1} e {nota2} tem a média {media}")

