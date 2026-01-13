horas_trabalhadas = float (input("Digite a quantidade de horas: "))
valor_hora = float (input("Digite o valor/hora: "))
#se
if (horas_trabalhadas >= 100):
    bonus = 500.00 
#se não
else:
    bonus = 0

salario = (horas_trabalhadas * valor_hora) + bonus

# .2f formato de número decimal com 2 casas depois da vírgula
print (f"O salário total é: R$ {salario:.2f}")
