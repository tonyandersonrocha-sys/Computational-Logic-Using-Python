# Manipulando listas - list

frutas = ["Maçã", "Banana", "Laranja", "Uva"]

print (frutas) # Ac

frutas.append ("Abacate") # Adiciona um item no final da lista
print (frutas)

frutas.insert (1, "Mamão") # Adiciona um item na posição desejada
print (frutas)

frutas.remove ("Laranja") # Remove um item da lista pelo nome
print (frutas)

fruta_removida = frutas.pop (2) # Remove o último item da lista
print (frutas)

tamanho = len (frutas) # Retorna o tamanho da lista
print (tamanho) 

frutas.sort () # Ordena a lista em ordem alfabética
print (frutas)

frutas.reverse () # Inverte a ordem da lista
print (frutas)

frutas = ["Maçã", "Banana", "Laranja", "Uva"]
for fruta in frutas: # Percorre a lista
    print (", ".join(frutas))

for indice, fruta in enumerate (frutas): # Percorre a lista com índice
    print (f"Índice {indice}: {fruta}")

for indice, fruta in enumerate (frutas):
    print (f"indice{indice}: {fruta}")



