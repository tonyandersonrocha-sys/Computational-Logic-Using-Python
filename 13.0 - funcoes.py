def mensagem():
    print("Olá Mundo!")

def calcular_desconto(preco):
    preco_final = preco * 0.8
    return preco_final

def soma (a, b):
    return a + b

valores = [50, 30, 40, 10,50]

mensagem()
valor_pagar = calcular_desconto(100)

print(f"Valor a pagar com desconto: R$ {valor_pagar:.2f}")

total = soma (10, 5)
print (f"A soma é {total}")

print ("### Valores com desconto ###")
for valor in valores:
    valor_desconto = calcular_desconto (valor)
    print (f"{valor_desconto:.2f}")