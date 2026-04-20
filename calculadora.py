num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

print("Escolha a operação:")
print("1 para Somar")
print("2 para Subtrair")

opcao = input("Qual sua escolha? ")

if opcao == "1":
    resultado = num1 + num2
    print(f"O resultado da soma é: {resultado}")
elif opcao == "2":
    resultado = num1 - num2
    print(f"O resultado da subtração é: {resultado}")
else:
    print("Opção inválida!")