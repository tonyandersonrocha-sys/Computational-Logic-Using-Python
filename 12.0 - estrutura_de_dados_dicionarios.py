# Manipulando dicionários em Python

cliente = {
    "Nome": "Tony", 
    "Cidade": "Taboão da Serra", 
    "Idade": "34",
    "anao_nasc": 1991,
    "ativo": False
}

print ("Minha lista de clientes é")
print ("-" * 25)

for chave, valor in cliente.items ():
    print(f"{chave}:{valor}")