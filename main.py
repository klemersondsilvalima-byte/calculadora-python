import time

def soma(a,b):
    soma = a + b
    return soma

def multiplicacao(a,b):
    multiplicar = a*b
    return multiplicar

def divisao(a,b):
    if b == 0:
        return "Erro Divisão por zero!"
    else:
        divisao = a / b
        return divisao

def subtracao(a,b):
    subtracao = a - b
    return subtracao
        
calculando = True

while calculando:
    print("Olá seja bem vindo a sua calculador!!!")
    print("O que deseja fazer? ")
    print("1. Somar")
    print("2. Multiplicar")
    print("3. Dividir")
    print("4. Subtraitr")
    print("5. Sair")

    opcao = input("Escolha sua opção: ")

    if opcao == "5":
        calculando = False
    
    elif opcao in ["1", "2", "3", "4"]:
        try:
            num1 = float(input("Digite um número: "))
            num2 = float(input("Digite outro número: "))

            if opcao == "1":
                time.sleep(2)
                totalsoma = soma(num1, num2)
                print(f"Resultado da soma {totalsoma}")

            if opcao == "2":
                time.sleep(2)
                totalmult = multiplicacao(num1, num2)
                print(f"Resultado da multiplicação {totalmult}")


            if opcao == "3":
                time.sleep(2)
                totaldiv = soma(num1, num2)
                print(f"Resultado da divisão {totaldiv}")

            if opcao == "4":
                time.sleep(2)
                totalsub = soma(num1, num2)
                print(f"Resultado da subtração {totalsub}")

            print("Deseja encerrar a calculadora? ")
            resposta = input("Digite sim para encerrar:").strip().lower()
            
            if resposta == "sim":
                break

        except ValueError:
            print("Somente números")

print("\nObrigado por usar a calculadora até logo!")

