# Manipulando conjuntos - sets

usuarios = {"ana", "maria", "ana"}
usuarios.add("felipe") # Adiciona um elemento
print (f"usuarios") # Acessa o conjunto

usuario_digitado = input("Digite o nome do usuário: ")
if usuario_digitado in usuarios:
    print(f"Usuário cadastrado!") # Verifica se o elemento está no conjunto
else:
    print(f"Usuário não cadastrado!")

novos_usuarios = {"felipe", "pedro", "marcos"}

print(usuarios) # Adiciona um elemento (não duplica)
print(novos_usuarios) # Acessa o conjunto atualizado

todos_usuarios =  usuarios.union(novos_usuarios) # União de conjuntos
print(f"União: {todos_usuarios}")

usuarios_comuns = usuarios.intersection(novos_usuarios) #Interseção de conjuntos
print(f"Interseção: {usuarios_comuns}")

usuarios_diferentes = usuarios.difference(novos_usuarios) # Diferença de conjuntos
print(f"Usuários diferentes: {usuarios_diferentes}")

print(len(todos_usuarios)) # Tamanho do conjunto

